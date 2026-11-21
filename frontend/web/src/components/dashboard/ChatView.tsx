import React, { useState, useEffect, useRef } from 'react';
import {
  conversationApi,
  chatApi,
  type Conversation,
  type ChatMessage,
  type SourceCitation,
} from '../../services/api';

export default function ChatView() {
  const [conversations, setConversations] = useState<Conversation[]>([]);
  const [activeConversationId, setActiveConversationId] = useState<string | null>(null);
  const [activeTitle, setActiveTitle] = useState<string>('New Chat');
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [inputMessage, setInputMessage] = useState('');
  const [isStreaming, setIsStreaming] = useState(false);
  const [loadingHistory, setLoadingHistory] = useState(false);
  const [expandedSources, setExpandedSources] = useState<Record<number, boolean>>({});

  const messagesEndRef = useRef<HTMLDivElement>(null);
  const abortControllerRef = useRef<(() => void) | null>(null);

  // Load conversations on mount
  useEffect(() => {
    loadConversations();
  }, []);

  const loadConversations = async () => {
    try {
      const list = await conversationApi.list();
      setConversations(list);
      if (list.length > 0 && !activeConversationId) {
        // Automatically select the most recent conversation
        selectConversation(list[0].conversation_id, list[0].title);
      }
    } catch (err) {
      console.error('Failed to load conversations:', err);
    }
  };

  const selectConversation = async (convId: string, title: string) => {
    setActiveConversationId(convId);
    setActiveTitle(title);
    setLoadingHistory(true);
    setExpandedSources({});

    try {
      const detail = await conversationApi.get(convId);
      const formatted: ChatMessage[] = (detail.messages || []).map((m) => ({
        id: m.id,
        role: m.role as 'user' | 'assistant',
        content: m.content,
        created_at: m.created_at,
      }));
      setMessages(formatted);
    } catch (err) {
      console.error('Failed to load conversation messages:', err);
    } finally {
      setLoadingHistory(false);
    }
  };

  const handleNewChat = () => {
    if (abortControllerRef.current) {
      abortControllerRef.current();
    }
    setActiveConversationId(null);
    setActiveTitle('New Chat');
    setMessages([]);
    setInputMessage('');
    setIsStreaming(false);
  };

  const handleDeleteConversation = async (e: React.MouseEvent, convId: string) => {
    e.stopPropagation();
    if (!window.confirm('Delete this conversation?')) return;

    try {
      await conversationApi.delete(convId);
      const updated = conversations.filter((c) => c.conversation_id !== convId);
      setConversations(updated);
      if (activeConversationId === convId) {
        if (updated.length > 0) {
          selectConversation(updated[0].conversation_id, updated[0].title);
        } else {
          handleNewChat();
        }
      }
    } catch (err) {
      console.error('Failed to delete conversation:', err);
    }
  };

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isStreaming]);

  const handleSend = () => {
    const text = inputMessage.trim();
    if (!text || isStreaming) return;

    setInputMessage('');

    // Append user message immediately
    const userMsg: ChatMessage = {
      role: 'user',
      content: text,
      created_at: new Date().toISOString(),
    };

    setMessages((prev) => [...prev, userMsg]);
    setIsStreaming(true);

    // Prepare placeholder assistant message
    const assistantIndex = messages.length + 1;
    let accumulatedContent = '';
    let currentSources: SourceCitation[] = [];
    let currentActions: string[] = [];
    let assignedConvId = activeConversationId;

    const stopStream = chatApi.stream(
      text,
      activeConversationId,
      {
        onMetadata: (meta) => {
          assignedConvId = meta.conversation_id;
          if (!activeConversationId && assignedConvId) {
            setActiveConversationId(assignedConvId);
            loadConversations();
          }
          currentSources = meta.sources || [];
          currentActions = meta.actions || [];

          setMessages((prev) => {
            const next = [...prev];
            if (next[assistantIndex]) {
              next[assistantIndex] = {
                ...next[assistantIndex],
                sources: currentSources,
                actions: currentActions,
              };
            }
            return next;
          });
        },
        onChunk: (chunk) => {
          accumulatedContent += chunk;
          setMessages((prev) => {
            const next = [...prev];
            if (!next[assistantIndex]) {
              next[assistantIndex] = {
                role: 'assistant',
                content: accumulatedContent,
                sources: currentSources,
                actions: currentActions,
              };
            } else {
              next[assistantIndex] = {
                ...next[assistantIndex],
                content: accumulatedContent,
              };
            }
            return next;
          });
        },
        onDone: () => {
          setIsStreaming(false);
          loadConversations();
        },
        onError: (err) => {
          setIsStreaming(false);
          setMessages((prev) => [
            ...prev,
            {
              role: 'assistant',
              content: `⚠️ Error: ${err}`,
            },
          ]);
        },
      }
    );

    abortControllerRef.current = stopStream;
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  const toggleSources = (idx: number) => {
    setExpandedSources((prev) => ({
      ...prev,
      [idx]: !prev[idx],
    }));
  };

  return (
    <div style={styles.container}>
      {/* Sidebar: Conversation history */}
      <div style={styles.convSidebar}>
        <div style={styles.sidebarHeader}>
          <button style={styles.newChatBtn} onClick={handleNewChat}>
            <span>+</span> New Chat
          </button>
        </div>

        <div style={styles.convList}>
          {conversations.map((c) => {
            const isSelected = c.conversation_id === activeConversationId;
            return (
              <div
                key={c.conversation_id}
                onClick={() => selectConversation(c.conversation_id, c.title)}
                style={{
                  ...styles.convItem,
                  ...(isSelected ? styles.convItemActive : {}),
                }}
              >
                <div style={styles.convItemText}>
                  <span style={styles.convItemIcon}>💬</span>
                  <span style={styles.convItemTitle}>{c.title || 'Untitled Chat'}</span>
                </div>
                <button
                  style={styles.deleteConvBtn}
                  onClick={(e) => handleDeleteConversation(e, c.conversation_id)}
                  title="Delete chat"
                >
                  ✕
                </button>
              </div>
            );
          })}
          {conversations.length === 0 && (
            <div style={styles.emptyConvNotice}>No past conversations yet.</div>
          )}
        </div>
      </div>

      {/* Main chat display */}
      <div style={styles.chatMain}>
        <div style={styles.chatTopBar}>
          <div>
            <h2 style={styles.chatTitle}>{activeTitle}</h2>
            <div style={styles.modeBadge}>
              <span style={styles.activeDot} /> Connected to Context Engine (RAG • Memory • Planner)
            </div>
          </div>
        </div>

        <div style={styles.messagesScroll}>
          {loadingHistory && (
            <div style={styles.loadingHistoryText}>Loading conversation history...</div>
          )}

          {!loadingHistory && messages.length === 0 && (
            <div style={styles.welcomeHero}>
              <div style={styles.welcomeEmoji}>🌸</div>
              <h2 style={styles.welcomeTitle}>Welcome to Poovi</h2>
              <p style={styles.welcomeSubtitle}>
                Your Personal AI Operating System. Ask anything, query your knowledge documents, or
                plan goals together.
              </p>

              <div style={styles.suggestionGrid}>
                {[
                  'What are the deadlock recovery techniques in our notes?',
                  'Help me plan a 4-week goal to learn System Design',
                  'Remember that I prefer concise, code-first explanations',
                  'What documents have been uploaded to my knowledge base?',
                ].map((suggestion, idx) => (
                  <button
                    key={idx}
                    style={styles.suggestionBtn}
                    onClick={() => {
                      setInputMessage(suggestion);
                    }}
                  >
                    "{suggestion}"
                  </button>
                ))}
              </div>
            </div>
          )}

          {messages.map((msg, idx) => {
            const isUser = msg.role === 'user';
            return (
              <div
                key={idx}
                style={{
                  ...styles.messageRow,
                  justifyContent: isUser ? 'flex-end' : 'flex-start',
                }}
              >
                <div
                  style={{
                    ...styles.messageBubble,
                    ...(isUser ? styles.userBubble : styles.assistantBubble),
                  }}
                >
                  <div style={styles.messageHeader}>
                    <span style={styles.roleLabel}>{isUser ? 'You' : 'Poovi AI'}</span>
                    {msg.created_at && (
                      <span style={styles.timestamp}>
                        {new Date(msg.created_at).toLocaleTimeString([], {
                          hour: '2-digit',
                          minute: '2-digit',
                        })}
                      </span>
                    )}
                  </div>

                  {/* Actions pill badges */}
                  {msg.actions && msg.actions.length > 0 && (
                    <div style={styles.actionsContainer}>
                      {msg.actions.map((act, aIdx) => (
                        <span key={aIdx} style={styles.actionPill}>
                          ⚡ {act}
                        </span>
                      ))}
                    </div>
                  )}

                  {/* Message body text */}
                  <div style={styles.messageContent}>{msg.content}</div>

                  {/* Source citations */}
                  {msg.sources && msg.sources.length > 0 && (
                    <div style={styles.sourcesWrapper}>
                      <button
                        style={styles.sourceToggleBtn}
                        onClick={() => toggleSources(idx)}
                      >
                        📚 {msg.sources.length} Verified Sources Used{' '}
                        {expandedSources[idx] ? '▲' : '▼'}
                      </button>

                      {expandedSources[idx] && (
                        <div style={styles.sourcesDropdown}>
                          {msg.sources.map((src, sIdx) => (
                            <div key={sIdx} style={styles.sourceCard}>
                              <div style={styles.sourceCardHeader}>
                                <span style={styles.sourceDocName}>
                                  📄 {src.filename} (Chunk #{src.chunk_index})
                                </span>
                                <span style={styles.sourceSimilarity}>
                                  Match: {(src.similarity * 100).toFixed(1)}%
                                </span>
                              </div>
                              <p style={styles.sourceExcerpt}>
                                "{src.excerpt.length > 200 ? src.excerpt.slice(0, 200) + '...' : src.excerpt}"
                              </p>
                            </div>
                          ))}
                        </div>
                      )}
                    </div>
                  )}
                </div>
              </div>
            );
          })}

          {isStreaming && (
            <div style={styles.streamingIndicator}>
              <span style={styles.pulseDot} /> Poovi is thinking & streaming...
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>

        {/* Input box */}
        <div style={styles.inputArea}>
          <div style={styles.inputBoxContainer}>
            <textarea
              style={styles.textarea}
              placeholder="Message Poovi... (Press Enter to send, Shift+Enter for newline)"
              value={inputMessage}
              onChange={(e) => setInputMessage(e.target.value)}
              onKeyDown={handleKeyDown}
              rows={1}
            />
            <button
              style={{
                ...styles.sendBtn,
                opacity: inputMessage.trim() && !isStreaming ? 1 : 0.4,
                cursor: inputMessage.trim() && !isStreaming ? 'pointer' : 'not-allowed',
              }}
              onClick={handleSend}
              disabled={!inputMessage.trim() || isStreaming}
            >
              ➔
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}

const styles: Record<string, React.CSSProperties> = {
  container: {
    display: 'flex',
    flex: 1,
    height: '100%',
    backgroundColor: '#0a0d14',
    overflow: 'hidden',
  },
  convSidebar: {
    width: '280px',
    backgroundColor: '#111827',
    borderRight: '1px solid rgba(255, 255, 255, 0.08)',
    display: 'flex',
    flexDirection: 'column',
  },
  sidebarHeader: {
    padding: '16px',
    borderBottom: '1px solid rgba(255, 255, 255, 0.06)',
  },
  newChatBtn: {
    width: '100%',
    padding: '10px 14px',
    backgroundColor: 'rgba(139, 92, 246, 0.15)',
    border: '1px solid rgba(139, 92, 246, 0.4)',
    color: '#c084fc',
    borderRadius: '8px',
    fontSize: '14px',
    fontWeight: '600',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    gap: '8px',
    cursor: 'pointer',
    transition: 'all 0.2s',
  },
  convList: {
    flex: 1,
    overflowY: 'auto',
    padding: '12px 8px',
    display: 'flex',
    flexDirection: 'column',
    gap: '4px',
  },
  convItem: {
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'space-between',
    padding: '10px 12px',
    borderRadius: '8px',
    color: '#94a3b8',
    cursor: 'pointer',
    transition: 'background-color 0.15s',
  },
  convItemActive: {
    backgroundColor: 'rgba(255, 255, 255, 0.08)',
    color: '#ffffff',
  },
  convItemText: {
    display: 'flex',
    alignItems: 'center',
    gap: '8px',
    overflow: 'hidden',
  },
  convItemIcon: {
    fontSize: '14px',
  },
  convItemTitle: {
    fontSize: '13px',
    whiteSpace: 'nowrap',
    overflow: 'hidden',
    textOverflow: 'ellipsis',
    maxWidth: '180px',
  },
  deleteConvBtn: {
    background: 'none',
    border: 'none',
    color: '#64748b',
    fontSize: '12px',
    cursor: 'pointer',
    padding: '2px 6px',
    borderRadius: '4px',
  },
  emptyConvNotice: {
    color: '#64748b',
    fontSize: '13px',
    textAlign: 'center',
    padding: '24px 12px',
  },
  chatMain: {
    flex: 1,
    display: 'flex',
    flexDirection: 'column',
    height: '100%',
    position: 'relative',
  },
  chatTopBar: {
    padding: '14px 24px',
    borderBottom: '1px solid rgba(255, 255, 255, 0.08)',
    backgroundColor: '#0e131f',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'space-between',
  },
  chatTitle: {
    fontSize: '16px',
    fontWeight: '600',
    color: '#f9fafb',
    margin: 0,
  },
  modeBadge: {
    fontSize: '11px',
    color: '#94a3b8',
    display: 'flex',
    alignItems: 'center',
    gap: '6px',
    marginTop: '3px',
  },
  activeDot: {
    width: '6px',
    height: '6px',
    borderRadius: '50%',
    backgroundColor: '#10b981',
  },
  messagesScroll: {
    flex: 1,
    overflowY: 'auto',
    padding: '24px',
    display: 'flex',
    flexDirection: 'column',
    gap: '18px',
  },
  loadingHistoryText: {
    color: '#94a3b8',
    textAlign: 'center',
    marginTop: '40px',
    fontSize: '14px',
  },
  welcomeHero: {
    display: 'flex',
    flexDirection: 'column',
    alignItems: 'center',
    justifyContent: 'center',
    textAlign: 'center',
    margin: 'auto',
    maxWidth: '600px',
    padding: '40px 20px',
  },
  welcomeEmoji: {
    fontSize: '48px',
    marginBottom: '12px',
  },
  welcomeTitle: {
    fontSize: '24px',
    fontWeight: '700',
    color: '#ffffff',
    margin: '0 0 8px 0',
  },
  welcomeSubtitle: {
    fontSize: '14px',
    color: '#94a3b8',
    lineHeight: 1.6,
    marginBottom: '28px',
  },
  suggestionGrid: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))',
    gap: '10px',
    width: '100%',
  },
  suggestionBtn: {
    backgroundColor: '#1e293b',
    border: '1px solid rgba(255, 255, 255, 0.08)',
    borderRadius: '10px',
    padding: '12px 14px',
    color: '#cbd5e1',
    fontSize: '13px',
    textAlign: 'left',
    cursor: 'pointer',
    transition: 'all 0.15s ease',
  },
  messageRow: {
    display: 'flex',
    width: '100%',
  },
  messageBubble: {
    maxWidth: '75%',
    borderRadius: '12px',
    padding: '14px 18px',
    lineHeight: 1.6,
    fontSize: '14px',
    wordBreak: 'break-word',
  },
  userBubble: {
    backgroundColor: '#8b5cf6',
    color: '#ffffff',
    borderBottomRightRadius: '2px',
  },
  assistantBubble: {
    backgroundColor: '#1e293b',
    color: '#f1f5f9',
    border: '1px solid rgba(255, 255, 255, 0.08)',
    borderBottomLeftRadius: '2px',
  },
  messageHeader: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: '6px',
    fontSize: '12px',
  },
  roleLabel: {
    fontWeight: '600',
    color: 'rgba(255, 255, 255, 0.8)',
  },
  timestamp: {
    fontSize: '10px',
    color: 'rgba(255, 255, 255, 0.4)',
  },
  messageContent: {
    whiteSpace: 'pre-wrap',
  },
  actionsContainer: {
    display: 'flex',
    flexWrap: 'wrap',
    gap: '6px',
    marginBottom: '10px',
  },
  actionPill: {
    fontSize: '11px',
    padding: '2px 8px',
    backgroundColor: 'rgba(168, 85, 247, 0.2)',
    border: '1px solid rgba(168, 85, 247, 0.4)',
    color: '#d8b4fe',
    borderRadius: '4px',
  },
  sourcesWrapper: {
    marginTop: '12px',
    borderTop: '1px solid rgba(255, 255, 255, 0.08)',
    paddingTop: '8px',
  },
  sourceToggleBtn: {
    backgroundColor: 'transparent',
    border: 'none',
    color: '#a78bfa',
    fontSize: '12px',
    fontWeight: '500',
    cursor: 'pointer',
    padding: 0,
    display: 'flex',
    alignItems: 'center',
    gap: '4px',
  },
  sourcesDropdown: {
    marginTop: '8px',
    display: 'flex',
    flexDirection: 'column',
    gap: '8px',
  },
  sourceCard: {
    backgroundColor: 'rgba(15, 23, 42, 0.6)',
    border: '1px solid rgba(255, 255, 255, 0.05)',
    borderRadius: '6px',
    padding: '8px 12px',
  },
  sourceCardHeader: {
    display: 'flex',
    justifyContent: 'space-between',
    fontSize: '12px',
    fontWeight: '500',
    marginBottom: '4px',
  },
  sourceDocName: {
    color: '#cbd5e1',
  },
  sourceSimilarity: {
    color: '#34d399',
    fontSize: '11px',
  },
  sourceExcerpt: {
    fontSize: '11px',
    color: '#94a3b8',
    margin: 0,
    fontStyle: 'italic',
  },
  streamingIndicator: {
    display: 'flex',
    alignItems: 'center',
    gap: '8px',
    fontSize: '13px',
    color: '#c084fc',
    padding: '6px 12px',
  },
  pulseDot: {
    width: '8px',
    height: '8px',
    borderRadius: '50%',
    backgroundColor: '#a855f7',
  },
  inputArea: {
    padding: '16px 24px',
    borderTop: '1px solid rgba(255, 255, 255, 0.08)',
    backgroundColor: '#0e131f',
  },
  inputBoxContainer: {
    display: 'flex',
    alignItems: 'center',
    backgroundColor: '#1e293b',
    border: '1px solid rgba(255, 255, 255, 0.12)',
    borderRadius: '12px',
    padding: '6px 12px',
  },
  textarea: {
    flex: 1,
    background: 'none',
    border: 'none',
    color: '#f9fafb',
    fontSize: '14px',
    outline: 'none',
    resize: 'none',
    minHeight: '24px',
    maxHeight: '120px',
  },
  sendBtn: {
    backgroundColor: '#8b5cf6',
    border: 'none',
    color: '#ffffff',
    width: '32px',
    height: '32px',
    borderRadius: '8px',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    fontSize: '15px',
    transition: 'all 0.15s ease',
  },
};

