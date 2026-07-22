const API_URL = process.env.NEXT_PUBLIC_API_URL;

export async function registerUser(data: {
  full_name: string;
  email: string;
  password: string;
}) {
  const res = await fetch(`${API_URL}/auth/register`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });

  if (!res.ok) throw new Error("Registration failed");
  return res.json();
}

export async function loginUser(data: {
  email: string;
  password: string;
}) {
  const res = await fetch(`${API_URL}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });

  if (!res.ok) throw new Error("Invalid credentials");
  return res.json();
}

export async function sendMessage(data: {
  message: string;
  chat_id?: string;
  model?: string;
}) {
  const token = localStorage.getItem("token");

  const res = await fetch(`${API_URL}/chat/send`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(data),
  });

  if (!res.ok) throw new Error("Failed to send message");
  return res.json();
}

export async function streamMessage(
  data: { message: string; chat_id?: string; model?: string },
  onEvent: (event: any) => void
) {
  const token = localStorage.getItem("token");

  const res = await fetch(`${API_URL}/chat/stream`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(data),
  });

  if (!res.ok) throw new Error("Failed to stream message");
  if (!res.body) throw new Error("No readable stream");

  const reader = res.body.getReader();
  const decoder = new TextDecoder("utf-8");
  let buffer = "";

  while (true) {
    const { value, done } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    
    // Split by newlines (SSE chunks)
    const lines = buffer.split("\n");
    buffer = lines.pop() || ""; // Keep the last incomplete line in the buffer

    for (const line of lines) {
      if (line.trim() !== "") {
        try {
          const parsed = JSON.parse(line);
          onEvent(parsed);
        } catch (e) {
          console.warn("Failed to parse chunk:", line);
        }
      }
    }
  }
}
