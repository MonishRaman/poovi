// API service for Poovi AI Operating System

const API_BASE = import.meta.env.VITE_API_BASE_URL || '/api/v1';

export interface User {
  id: string;
  name: string;
  email: string;
  username: string;
  is_active: boolean;
  is_verified: boolean;
  created_at: string;
}

export interface SourceCitation {
  document_id: string;
  filename: string;
  chunk_index: number;
  similarity: number;
  excerpt: string;
}

export interface ChatMessage {
  id?: string;
  role: 'user' | 'assistant' | 'system';
  content: string;
  sources?: SourceCitation[];
  actions?: string[];
  created_at?: string;
}

export interface Conversation {
  conversation_id: string;
  title: string;
  created_at: string;
}

export interface ConversationDetail {
  conversation_id: string;
  title: string;
  messages: Array<{
    id: string;
    role: string;
    content: string;
    created_at: string;
  }>;
}

export interface DocumentItem {
  id: string;
  filename: string;
  title: string | null;
  file_type: string;
  size: number;
  status: string;
  created_at: string;
}

export interface KnowledgeListResponse {
  documents: DocumentItem[];
  stats: {
    total_documents: number;
    total_chunks: number;
    storage_used_bytes: number;
  };
}

export interface Goal {
  id: string;
  title: string;
  description?: string;
  category?: string;
  priority?: string;
  status?: string;
  progress?: number;
  target_date?: string;
  created_at: string;
}

export interface Memory {
  id: string;
  content: string;
  category?: string;
  importance?: number;
  created_at: string;
}

export interface BrainSnapshot {
  user_identity?: {
    name?: string;
    role?: string;
    technical_level?: string;
    domain_interests?: string[];
  };
  current_focus?: string;
  learning_style?: string;
  communication_style?: string;
  ambitions?: string[];
  key_memories?: string[];
}

function getToken(): string | null {
  return localStorage.getItem('poovi_token');
}

export function setToken(token: string | null) {
  if (token) {
    localStorage.setItem('poovi_token', token);
  } else {
    localStorage.removeItem('poovi_token');
  }
}

async function request<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
  const token = getToken();
  const headers = new Headers(options.headers || {});

  if (token && !headers.has('Authorization')) {
    headers.set('Authorization', `Bearer ${token}`);
  }

  if (!headers.has('Content-Type') && !(options.body instanceof FormData)) {
    headers.set('Content-Type', 'application/json');
  }

  const url = endpoint.startsWith('http') ? endpoint : `${API_BASE}${endpoint}`;

  const response = await fetch(url, {
    ...options,
    headers,
  });

  if (response.status === 401) {
    setToken(null);
    if (!window.location.pathname.includes('/login')) {
      window.location.href = '/login';
    }
    throw new Error('Session expired. Please log in again.');
  }

  if (!response.ok) {
    let errorMessage = `HTTP ${response.status}: ${response.statusText}`;
    try {
      const errorJson = await response.json();
      errorMessage = errorJson.detail || errorJson.error || errorMessage;
    } catch {
      // Keep default error message
    }
    throw new Error(errorMessage);
  }

  if (response.status === 204) {
    return {} as T;
  }

  return response.json();
}

// ---------------------------------------------------------------------------
// Auth APIs
// ---------------------------------------------------------------------------
export const authApi = {
  async login(email: string, password: string): Promise<{ access_token: string; token_type: string }> {
    const res = await request<{ access_token: string; token_type: string }>('/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    });
    setToken(res.access_token);
    return res;
  },

  async register(name: string, username: string, email: string, password: string): Promise<User> {
    return request<User>('/auth/register', {
      method: 'POST',
      body: JSON.stringify({ name, username, email, password }),
    });
  },

  async getMe(): Promise<User> {
    return request<User>('/users/me');
  },

  async forgotPassword(email: string): Promise<{ message: string; reset_token?: string }> {
    return request('/auth/forgot-password', {
      method: 'POST',
      body: JSON.stringify({ email }),
    });
  },

  async resetPassword(token: string, newPassword: string): Promise<{ message: string }> {
    return request('/auth/reset-password', {
      method: 'POST',
      body: JSON.stringify({ token, new_password: newPassword }),
    });
  },

  logout() {
    setToken(null);
    window.location.href = '/login';
  },
};

// ---------------------------------------------------------------------------
// Conversation APIs
// ---------------------------------------------------------------------------
export const conversationApi = {
  async list(): Promise<Conversation[]> {
    return request<Conversation[]>('/conversations');
  },

  async get(id: string): Promise<ConversationDetail> {
    return request<ConversationDetail>(`/conversations/${id}`);
  },

  async create(title?: string): Promise<Conversation> {
    return request<Conversation>('/conversations', {
      method: 'POST',
      body: JSON.stringify({ title: title || 'New Conversation' }),
    });
  },

  async rename(id: string, title: string): Promise<Conversation> {
    return request<Conversation>(`/conversations/${id}`, {
      method: 'PATCH',
      body: JSON.stringify({ title }),
    });
  },

  async delete(id: string): Promise<void> {
    return request<void>(`/conversations/${id}`, {
      method: 'DELETE',
    });
  },
};

// ---------------------------------------------------------------------------
// Chat APIs (Sync and SSE Streaming)
// ---------------------------------------------------------------------------
export const chatApi = {
  async send(message: string, conversationId?: string | null): Promise<{
    response: string;
    conversation_id: string;
    sources: SourceCitation[];
    actions: string[];
  }> {
    return request('/chat', {
      method: 'POST',
      body: JSON.stringify({
        message,
        conversation_id: conversationId || null,
      }),
    });
  },

  stream(
    message: string,
    conversationId: string | null,
    callbacks: {
      onMetadata?: (data: { conversation_id: string; sources: SourceCitation[]; actions: string[] }) => void;
      onChunk?: (text: string) => void;
      onDone?: () => void;
      onError?: (err: string) => void;
    }
  ): () => void {
    const controller = new AbortController();
    const token = getToken();

    const url = `${API_BASE}/chat/stream`;

    (async () => {
      try {
        const response = await fetch(url, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            ...(token ? { Authorization: `Bearer ${token}` } : {}),
          },
          body: JSON.stringify({
            message,
            conversation_id: conversationId || null,
          }),
          signal: controller.signal,
        });

        if (!response.ok) {
          const errText = await response.text();
          callbacks.onError?.(`HTTP ${response.status}: ${errText}`);
          return;
        }

        const reader = response.body?.getReader();
        if (!reader) {
          callbacks.onError?.('Readable stream not supported by browser.');
          return;
        }

        const decoder = new TextDecoder('utf-8');
        let buffer = '';

        while (true) {
          const { done, value } = await reader.read();
          if (done) break;

          buffer += decoder.decode(value, { stream: true });
          const events = buffer.split('\n\n');
          // Keep the last incomplete slice in the buffer
          buffer = events.pop() || '';

          for (const rawEvent of events) {
            if (!rawEvent.trim()) continue;

            const lines = rawEvent.split('\n');
            let eventType = '';
            let dataStr = '';

            for (const line of lines) {
              if (line.startsWith('event: ')) {
                eventType = line.slice(7).trim();
              } else if (line.startsWith('data: ')) {
                dataStr = line.slice(6);
              }
            }

            if (eventType === 'metadata') {
              try {
                const meta = JSON.parse(dataStr);
                callbacks.onMetadata?.(meta);
              } catch (e) {
                console.error('Failed to parse metadata SSE:', e);
              }
            } else if (eventType === 'chunk') {
              try {
                const parsed = JSON.parse(dataStr);
                callbacks.onChunk?.(parsed.text || '');
              } catch {
                callbacks.onChunk?.(dataStr);
              }
            } else if (eventType === 'done') {
              callbacks.onDone?.();
            } else if (eventType === 'error') {
              callbacks.onError?.(dataStr);
            }
          }
        }

        callbacks.onDone?.();
      } catch (err: any) {
        if (err.name !== 'AbortError') {
          callbacks.onError?.(err.message || 'Stream connection error');
        }
      }
    })();

    // Return abort function
    return () => controller.abort();
  },
};

// ---------------------------------------------------------------------------
// Knowledge Base APIs
// ---------------------------------------------------------------------------
export const knowledgeApi = {
  async list(): Promise<KnowledgeListResponse> {
    return request<KnowledgeListResponse>('/knowledge/documents');
  },

  async upload(file: File): Promise<any> {
    const formData = new FormData();
    formData.append('file', file);
    return request('/knowledge/upload', {
      method: 'POST',
      body: formData,
    });
  },

  async delete(documentId: string): Promise<{ message: string }> {
    return request(`/knowledge/documents/${documentId}`, {
      method: 'DELETE',
    });
  },

  async search(query: string, limit = 5): Promise<{ query: string; results: any[] }> {
    return request('/knowledge/search', {
      method: 'POST',
      body: JSON.stringify({ query, limit }),
    });
  },
};

// ---------------------------------------------------------------------------
// Goals & Planner APIs
// ---------------------------------------------------------------------------
export const goalsApi = {
  async list(): Promise<Goal[]> {
    return request<Goal[]>('/goals');
  },

  async create(data: {
    title: string;
    description?: string;
    category?: string;
    priority?: string;
    status?: string;
    progress?: number;
    target_date?: string;
  }): Promise<Goal> {
    return request<Goal>('/goals', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  },

  async delete(goalId: string): Promise<{ message: string }> {
    return request(`/goals/${goalId}`, {
      method: 'DELETE',
    });
  },
};

export const plannerApi = {
  async listPlans(): Promise<any[]> {
    return request<any[]>('/planner');
  },

  async generatePlan(goalId: string): Promise<any> {
    return request(`/planner/${goalId}`, {
      method: 'POST',
    });
  },

  async updateTask(taskId: string, data: { completed?: boolean; title?: string }): Promise<any> {
    return request(`/planner/tasks/${taskId}`, {
      method: 'PATCH',
      body: JSON.stringify(data),
    });
  },
};

// ---------------------------------------------------------------------------
// Memory APIs
// ---------------------------------------------------------------------------
export const memoryApi = {
  async list(): Promise<Memory[]> {
    return request<Memory[]>('/memories');
  },

  async create(data: { content: string; category?: string; importance?: number }): Promise<Memory> {
    return request<Memory>('/memories', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  },

  async update(id: string, data: { content?: string; category?: string; importance?: number }): Promise<Memory> {
    return request<Memory>(`/memories/${id}`, {
      method: 'PUT',
      body: JSON.stringify(data),
    });
  },

  async delete(id: string): Promise<{ message: string }> {
    return request(`/memories/${id}`, {
      method: 'DELETE',
    });
  },
};

// ---------------------------------------------------------------------------
// Brain APIs
// ---------------------------------------------------------------------------
export const brainApi = {
  async get(): Promise<BrainSnapshot> {
    return request<BrainSnapshot>('/brain');
  },
};

// ---------------------------------------------------------------------------
// User & GDPR APIs
// ---------------------------------------------------------------------------
export const userApi = {
  async exportData(): Promise<any> {
    const data = await request<any>('/users/me/export');
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `poovi_user_export_${new Date().toISOString().split('T')[0]}.json`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
    return data;
  },

  async deleteAccount(): Promise<{ message: string }> {
    const res = await request<{ message: string }>('/users/me', {
      method: 'DELETE',
    });
    setToken(null);
    return res;
  },
};

