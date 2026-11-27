
const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export async function apiRequest(endpoint, options = {}) {
  const response = await fetch(`${API_URL}${endpoint}`, {
    headers: {
      "Content-Type": "application/json",
      ...options.headers,
    },
    ...options,
  });

  if (!response.ok) {
    let message = "Ocorreu um erro na comunicação com o servidor.";

    try {
      const data = await response.json();
      message =
        typeof data.detail === "string"
          ? data.detail
          : JSON.stringify(data.detail || data);
    } catch {
      // Mantém a mensagem padrão quando não há resposta JSON.
    }

    throw new Error(message);
  }

  if (response.status === 204) {
    return null;
  }

  return response.json();
}

export const api = {
  list: (endpoint) => apiRequest(endpoint),

  create: (endpoint, data) =>
    apiRequest(endpoint, {
      method: "POST",
      body: JSON.stringify(data),
    }),

  update: (endpoint, id, data) =>
    apiRequest(`${endpoint}${id}`, {
      method: "PUT",
      body: JSON.stringify(data),
    }),

  remove: (endpoint, id) =>
    apiRequest(`${endpoint}${id}`, {
      method: "DELETE",
    }),
};
