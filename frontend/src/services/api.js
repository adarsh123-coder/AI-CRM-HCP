import axios from 'axios'

const API_BASE =
  import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

const client = axios.create({ baseURL: API_BASE })

export async function sendChatMessage(sessionId, message, currentFormState) {
  const { data } = await client.post('/chat', {
    session_id: sessionId,
    message,
    current_form_state: currentFormState,
  })
  return data // { reply, updated_form_state, tool_calls }
}

export async function fetchInteractions() {
  const { data } = await client.get('/interactions')
  return data
}

export async function fetchDashboardAnalytics() {
  const { data } = await client.get("/analytics/dashboard");
  return data;
}