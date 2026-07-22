import re
import logging
from app.memory.models import MemoryFact
from app.memory.service import save_user_facts, retrieve_memory_context
from app.models.project import ProjectFile

logger = logging.getLogger(__name__)

# Expanded fact extraction patterns for Phase 4 memory
FACT_PATTERNS = [
    # Personal info
    (re.compile(r"my name is (.+)", re.IGNORECASE), "personal", "Name is {}"),
    (re.compile(r"i am (.+?) (?:years old|yr)", re.IGNORECASE), "personal", "Age is {}"),
    (re.compile(r"i live in (.+)", re.IGNORECASE), "personal", "Lives in {}"),
    (re.compile(r"i speak (.+)", re.IGNORECASE), "personal", "Speaks {}"),

    # Company / work
    (re.compile(r"my company (?:name )?is (.+)", re.IGNORECASE), "company", "Company name is {}"),
    (re.compile(r"i work at (.+)", re.IGNORECASE), "company", "Works at {}"),
    (re.compile(r"i am (?:a |the )?(.+?) at", re.IGNORECASE), "company", "Role is {}"),
    (re.compile(r"our company is (.+)", re.IGNORECASE), "company", "Company is {}"),
    (re.compile(r"we are building (.+)", re.IGNORECASE), "company", "Building {}"),

    # Project
    (re.compile(r"my project (?:name )?is (.+)", re.IGNORECASE), "project", "Project name is {}"),
    (re.compile(r"i am building (.+)", re.IGNORECASE), "project", "Building {}"),
    (re.compile(r"i am working on (.+)", re.IGNORECASE), "project", "Working on {}"),
    (re.compile(r"we use (.+?) (?:for|as|in)", re.IGNORECASE), "project", "Uses {}"),
    (re.compile(r"our (?:tech )?stack (?:is|includes) (.+)", re.IGNORECASE), "project", "Tech stack: {}"),

    # Goals / deadlines
    (re.compile(r"my goal is (.+)", re.IGNORECASE), "goal", "Goal: {}"),
    (re.compile(r"i want to (.+)", re.IGNORECASE), "goal", "Goal: {}"),
    (re.compile(r"deadline (?:is|for) (.+)", re.IGNORECASE), "deadline", "Deadline: {}"),
    (re.compile(r"due by (.+)", re.IGNORECASE), "deadline", "Due by {}"),

    # Skills / preferences
    (re.compile(r"i am good at (.+)", re.IGNORECASE), "skill", "Skilled in {}"),
    (re.compile(r"i have experience with (.+)", re.IGNORECASE), "skill", "Experienced with {}"),
    (re.compile(r"i (?:like|love|prefer) (.+)", re.IGNORECASE), "preference", "Likes {}"),
    (re.compile(r"my favorite (.+?) is (.+)", re.IGNORECASE), "preference", "Favorite {} is {}"),
    (re.compile(r"i (?:don'?t like|hate|dislike) (.+)", re.IGNORECASE), "preference", "Dislikes {}"),
]


def extract_facts(prompt: str) -> list[MemoryFact]:
    """Extract facts from prompt using pattern matching."""
    facts: list[MemoryFact] = []
    for pattern, category, template in FACT_PATTERNS:
        match = pattern.search(prompt)
        if not match:
            continue

        groups = match.groups()
        if len(groups) == 1:
            fact_text = template.format(groups[0].strip().rstrip("."))
        elif len(groups) == 2:
            fact_text = template.format(groups[0].strip(), groups[1].strip().rstrip("."))
        else:
            continue

        facts.append(MemoryFact(content=fact_text, category=category))
    return facts


def process_memory(prompt: str, user_id: str, project_id: str = None) -> str:
    """Save new facts and return a memory context string for prompt enrichment."""
    if not user_id:
        return ""

    project_context = None
    if project_id:
        db = SessionLocal()
        try:
            project_files = db.query(ProjectFile).filter(ProjectFile.project_id == project_id).all()
            if project_files:
                buffer = ["### ACTIVE PROJECT FILES ###"]
                for pf in project_files:
                    if pf.content:
                        buffer.append(f"--- File: {pf.filename} ---")
                        buffer.append(pf.content)
                project_context = "\n".join(buffer)
        finally:
            db.close()

    facts = extract_facts(prompt)
    if facts:
        logger.info(f"Memory | Extracted {len(facts)} fact(s) from prompt")
        save_user_facts(user_id, facts)

    memory_context = retrieve_memory_context(user_id, prompt, project_context=project_context)
    return memory_context.render()

