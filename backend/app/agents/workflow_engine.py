import logging
from typing import Dict, Any, List
from app.ai_router.model_selector import resolve_model
from app.agents.agent_manager import run_agentic_loop

logger = logging.getLogger(__name__)

class WorkflowEngine:
    """
    Executes a DAG (Directed Acyclic Graph) of AI Agents and Tools.
    This provides the backend foundation for Zynthra Studio (Phase 9).
    """

    def __init__(self, nodes: List[Dict[str, Any]], edges: List[Dict[str, Any]]):
        self.nodes = {n["id"]: n for n in nodes}
        self.edges = edges
        self.adjacency_list = self._build_adjacency_list()
        self.results = {}

    def _build_adjacency_list(self) -> Dict[str, List[str]]:
        adj = {node_id: [] for node_id in self.nodes.keys()}
        for edge in self.edges:
            source = edge.get("source")
            target = edge.get("target")
            if source in adj and target in adj:
                adj[source].append(target)
        return adj

    def _find_start_nodes(self) -> List[str]:
        # Nodes with no incoming edges
        incoming_counts = {node_id: 0 for node_id in self.nodes.keys()}
        for edge in self.edges:
            target = edge.get("target")
            if target in incoming_counts:
                incoming_counts[target] += 1
                
        return [node_id for node_id, count in incoming_counts.items() if count == 0]

    def execute(self, initial_payload: str = "") -> Dict[str, Any]:
        """
        Executes the workflow graph synchronously.
        In a full enterprise implementation, this would use Celery/RabbitMQ.
        """
        start_nodes = self._find_start_nodes()
        if not start_nodes:
            raise ValueError("Invalid workflow: No trigger/start node found.")

        # Breadth-First Execution (simplistic DAG runner)
        queue = start_nodes.copy()
        visited = set()

        # Seed the trigger node with the initial payload
        for start_id in start_nodes:
            self.results[start_id] = initial_payload

        while queue:
            current_id = queue.pop(0)
            if current_id in visited:
                continue

            node = self.nodes[current_id]
            node_type = node.get("type")
            node_data = node.get("data", {})

            logger.info(f"Executing Node: {current_id} ({node_type})")

            # Determine input context from parent nodes
            incoming_edges = [e for e in self.edges if e.get("target") == current_id]
            parent_contexts = [str(self.results.get(e["source"], "")) for e in incoming_edges if e["source"] in self.results]
            combined_input = "\n\n".join(parent_contexts) if parent_contexts else initial_payload

            # Execute based on type
            try:
                if node_type == "trigger":
                    # Trigger just passes the payload forward
                    self.results[current_id] = combined_input

                elif node_type == "agent":
                    # An Agent node runs the ReAct loop
                    system_prompt = node_data.get("systemPrompt", "You are a helpful AI.")
                    model_key = node_data.get("model", "gpt-4o")
                    model_id = resolve_model(model_key)
                    
                    # We pass the output of the previous node as the prompt to this agent
                    prompt = f"Previous Workflow Step Output:\n{combined_input}\n\nTask: Process this data according to your system prompt."
                    
                    # For MVP, workflow agents don't have tools explicitly attached unless via node logic, 
                    # but we can look ahead at connected 'tool' nodes.
                    # As a shortcut, if the agent connects to a tool, we give it that tool.
                    attached_tools = []
                    for child_id in self.adjacency_list[current_id]:
                        child_node = self.nodes[child_id]
                        if child_node.get("type") == "tool":
                            attached_tools.append(child_node.get("data", {}).get("toolName", ""))
                            
                    reply = run_agentic_loop(
                        prompt=prompt,
                        system_prompt=system_prompt,
                        memory_context="", # Skip memory for automated pipelines unless specified
                        model_id=model_id,
                        tool_names=[t for t in attached_tools if t]
                    )
                    self.results[current_id] = reply

                elif node_type == "tool":
                    # Tool nodes are technically executed by the Agent node before them in our architecture,
                    # but if executed independently, we could run them raw.
                    # For now, we just pass the input through since the agent already used it.
                    self.results[current_id] = combined_input

                else:
                    self.results[current_id] = f"Unsupported node type: {node_type}"

            except Exception as e:
                logger.error(f"Error executing node {current_id}: {str(e)}")
                self.results[current_id] = f"Error: {str(e)}"

            visited.add(current_id)

            # Add children to queue
            for child_id in self.adjacency_list[current_id]:
                if child_id not in visited and child_id not in queue:
                    queue.append(child_id)

        return self.results
