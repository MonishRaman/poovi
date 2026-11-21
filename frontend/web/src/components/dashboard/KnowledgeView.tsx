import React, { useState, useEffect, useRef } from 'react';
import {
  knowledgeApi,
  type DocumentItem,
  type KnowledgeListResponse,
} from '../../services/api';

export default function KnowledgeView() {
  const [data, setData] = useState<KnowledgeListResponse>({
    documents: [],
    stats: { total_documents: 0, total_chunks: 0, storage_used_bytes: 0 },
  });
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [uploadError, setUploadError] = useState<string | null>(null);

  // Search tester states
  const [searchQuery, setSearchQuery] = useState('');
  const [searching, setSearching] = useState(false);
  const [searchResults, setSearchResults] = useState<any[] | null>(null);

  const fileInputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    loadDocuments();
  }, []);

  const loadDocuments = async () => {
    try {
      setLoading(true);
      const res = await knowledgeApi.list();
      setData(res);
    } catch (err: any) {
      console.error('Failed to load documents:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleFileUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files;
    if (!files || files.length === 0) return;

    const file = files[0];
    setUploading(true);
    setUploadError(null);

    try {
      await knowledgeApi.upload(file);
      await loadDocuments();
      if (fileInputRef.current) {
        fileInputRef.current.value = '';
      }
    } catch (err: any) {
      setUploadError(err.message || 'Failed to upload document');
    } finally {
      setUploading(false);
    }
  };

  const handleDelete = async (docId: string, filename: string) => {
    if (!window.confirm(`Delete document "${filename}" and its vector embeddings?`)) return;

    try {
      await knowledgeApi.delete(docId);
      await loadDocuments();
    } catch (err: any) {
      alert(`Delete failed: ${err.message}`);
    }
  };

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!searchQuery.trim()) return;

    setSearching(true);
    try {
      const res = await knowledgeApi.search(searchQuery.trim(), 5);
      setSearchResults(res.results || []);
    } catch (err: any) {
      alert(`Search error: ${err.message}`);
    } finally {
      setSearching(false);
    }
  };

  const formatBytes = (bytes: number) => {
    if (bytes === 0) return '0 B';
    const k = 1024;
    const sizes = ['B', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(1)) + ' ' + sizes[i];
  };

  return (
    <div style={styles.container}>
      <div style={styles.header}>
        <div>
          <h1 style={styles.title}>Knowledge Base (RAG)</h1>
          <p style={styles.subtitle}>
            Upload PDF, TXT, or Markdown documents. Poovi extracts, chunks, generates 768-d vector
            embeddings, and uses them for grounded answers.
          </p>
        </div>
      </div>

      {/* Stats Cards */}
      <div style={styles.statsGrid}>
        <div style={styles.statCard}>
          <div style={styles.statLabel}>Total Documents</div>
          <div style={styles.statValue}>{data.stats.total_documents}</div>
        </div>
        <div style={styles.statCard}>
          <div style={styles.statLabel}>Embedded Chunks</div>
          <div style={styles.statValue}>{data.stats.total_chunks}</div>
        </div>
        <div style={styles.statCard}>
          <div style={styles.statLabel}>Storage Used</div>
          <div style={styles.statValue}>{formatBytes(data.stats.storage_used_bytes)}</div>
        </div>
      </div>

      {/* Upload Dropzone */}
      <div style={styles.uploadCard}>
        <input
          type="file"
          ref={fileInputRef}
          style={{ display: 'none' }}
          accept=".pdf,.txt,.md"
          onChange={handleFileUpload}
        />
        <div style={styles.uploadContent}>
          <div style={styles.uploadIcon}>📄</div>
          <h3 style={styles.uploadTitle}>
            {uploading ? 'Processing & Vectorizing Document...' : 'Upload New Document'}
          </h3>
          <p style={styles.uploadHint}>
            Supported formats: PDF, Markdown, Text. Documents are chunked and embedded with Gemini.
          </p>

          <button
            style={{
              ...styles.uploadBtn,
              opacity: uploading ? 0.6 : 1,
              cursor: uploading ? 'wait' : 'pointer',
            }}
            onClick={() => fileInputRef.current?.click()}
            disabled={uploading}
          >
            {uploading ? 'Vectorizing...' : 'Select File to Upload'}
          </button>

          {uploadError && <div style={styles.errorBanner}>{uploadError}</div>}
        </div>
      </div>

      {/* Document List */}
      <div style={styles.section}>
        <h2 style={styles.sectionTitle}>Uploaded Documents ({data.documents.length})</h2>

        {loading ? (
          <div style={styles.emptyState}>Loading documents...</div>
        ) : data.documents.length === 0 ? (
          <div style={styles.emptyState}>
            No documents in your knowledge base yet. Upload your first PDF or note above!
          </div>
        ) : (
          <div style={styles.tableWrapper}>
            <table style={styles.table}>
              <thead>
                <tr style={styles.trHead}>
                  <th style={styles.th}>Filename</th>
                  <th style={styles.th}>Type</th>
                  <th style={styles.th}>Size</th>
                  <th style={styles.th}>Status</th>
                  <th style={styles.th}>Uploaded</th>
                  <th style={styles.th}>Actions</th>
                </tr>
              </thead>
              <tbody>
                {data.documents.map((doc: DocumentItem) => (
                  <tr key={doc.id} style={styles.trBody}>
                    <td style={styles.tdFile}>
                      <span style={{ marginRight: '8px' }}>📄</span>
                      {doc.filename}
                    </td>
                    <td style={styles.td}>{(doc.file_type || 'file').toUpperCase()}</td>
                    <td style={styles.td}>{formatBytes(doc.size)}</td>
                    <td style={styles.td}>
                      <span
                        style={{
                          ...styles.statusBadge,
                          backgroundColor:
                            doc.status === 'ready'
                              ? 'rgba(16, 185, 129, 0.15)'
                              : 'rgba(245, 158, 11, 0.15)',
                          color: doc.status === 'ready' ? '#34d399' : '#fbbf24',
                        }}
                      >
                        {doc.status.toUpperCase()}
                      </span>
                    </td>
                    <td style={styles.td}>
                      {new Date(doc.created_at).toLocaleDateString([], {
                        month: 'short',
                        day: 'numeric',
                        year: 'numeric',
                      })}
                    </td>
                    <td style={styles.td}>
                      <button
                        style={styles.deleteBtn}
                        onClick={() => handleDelete(doc.id, doc.filename)}
                      >
                        Delete
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      {/* Semantic Search Tester */}
      <div style={styles.section}>
        <h2 style={styles.sectionTitle}>Semantic Vector Search Explorer</h2>
        <p style={styles.sectionSubtitle}>
          Test direct cosine similarity matching against your uploaded document chunks.
        </p>

        <form onSubmit={handleSearch} style={styles.searchForm}>
          <input
            type="text"
            placeholder="Type a concept or query (e.g. 'deadlock prevention banker algorithm')..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            style={styles.searchInput}
          />
          <button
            type="submit"
            style={styles.searchBtn}
            disabled={searching || !searchQuery.trim()}
          >
            {searching ? 'Searching...' : 'Search Vectors'}
          </button>
        </form>

        {searchResults && (
          <div style={styles.resultsContainer}>
            <div style={styles.resultsHeader}>
              Found {searchResults.length} relevant chunks for "{searchQuery}"
            </div>
            {searchResults.length === 0 ? (
              <div style={styles.emptyResults}>No chunks exceeded the similarity threshold.</div>
            ) : (
              <div style={styles.resultsGrid}>
                {searchResults.map((res, i) => (
                  <div key={i} style={styles.chunkCard}>
                    <div style={styles.chunkMeta}>
                      <span style={styles.chunkDocName}>
                        📄 Chunk #{res.chunk_index ?? i} (Doc: {res.document_id?.slice(0, 8)}...)
                      </span>
                      <span style={styles.chunkScore}>
                        Similarity: {((res.similarity ?? 0.8) * 100).toFixed(1)}%
                      </span>
                    </div>
                    <p style={styles.chunkText}>"{res.content || res.excerpt}"</p>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}

const styles: Record<string, React.CSSProperties> = {
  container: {
    padding: '32px',
    overflowY: 'auto',
    flex: 1,
    height: '100%',
    backgroundColor: '#0a0d14',
  },
  header: {
    marginBottom: '24px',
  },
  title: {
    fontSize: '24px',
    fontWeight: '700',
    color: '#f9fafb',
    margin: '0 0 6px 0',
  },
  subtitle: {
    fontSize: '14px',
    color: '#94a3b8',
    margin: 0,
    maxWidth: '700px',
    lineHeight: 1.5,
  },
  statsGrid: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
    gap: '16px',
    marginBottom: '24px',
  },
  statCard: {
    backgroundColor: '#111827',
    border: '1px solid rgba(255, 255, 255, 0.08)',
    borderRadius: '12px',
    padding: '18px 20px',
  },
  statLabel: {
    fontSize: '12px',
    fontWeight: '500',
    color: '#94a3b8',
    marginBottom: '6px',
  },
  statValue: {
    fontSize: '24px',
    fontWeight: '700',
    color: '#f9fafb',
  },
  uploadCard: {
    backgroundColor: '#111827',
    border: '2px dashed rgba(139, 92, 246, 0.3)',
    borderRadius: '14px',
    padding: '32px',
    textAlign: 'center',
    marginBottom: '32px',
  },
  uploadContent: {
    display: 'flex',
    flexDirection: 'column',
    alignItems: 'center',
  },
  uploadIcon: {
    fontSize: '36px',
    marginBottom: '8px',
  },
  uploadTitle: {
    fontSize: '16px',
    fontWeight: '600',
    color: '#f9fafb',
    margin: '0 0 4px 0',
  },
  uploadHint: {
    fontSize: '13px',
    color: '#94a3b8',
    margin: '0 0 16px 0',
  },
  uploadBtn: {
    backgroundColor: '#8b5cf6',
    border: 'none',
    color: '#ffffff',
    padding: '10px 20px',
    borderRadius: '8px',
    fontSize: '14px',
    fontWeight: '600',
    boxShadow: '0 4px 12px rgba(139, 92, 246, 0.3)',
  },
  errorBanner: {
    marginTop: '12px',
    color: '#ef4444',
    fontSize: '13px',
  },
  section: {
    marginBottom: '36px',
  },
  sectionTitle: {
    fontSize: '18px',
    fontWeight: '600',
    color: '#f9fafb',
    margin: '0 0 6px 0',
  },
  sectionSubtitle: {
    fontSize: '13px',
    color: '#94a3b8',
    margin: '0 0 14px 0',
  },
  emptyState: {
    backgroundColor: '#111827',
    border: '1px solid rgba(255, 255, 255, 0.08)',
    borderRadius: '10px',
    padding: '32px',
    textAlign: 'center',
    color: '#94a3b8',
    fontSize: '14px',
  },
  tableWrapper: {
    backgroundColor: '#111827',
    border: '1px solid rgba(255, 255, 255, 0.08)',
    borderRadius: '12px',
    overflow: 'hidden',
  },
  table: {
    width: '100%',
    borderCollapse: 'collapse',
    textAlign: 'left',
  },
  trHead: {
    borderBottom: '1px solid rgba(255, 255, 255, 0.08)',
    backgroundColor: '#0e131f',
  },
  th: {
    padding: '12px 16px',
    fontSize: '12px',
    fontWeight: '600',
    color: '#94a3b8',
  },
  trBody: {
    borderBottom: '1px solid rgba(255, 255, 255, 0.04)',
  },
  td: {
    padding: '14px 16px',
    fontSize: '13px',
    color: '#cbd5e1',
  },
  tdFile: {
    padding: '14px 16px',
    fontSize: '13px',
    color: '#f9fafb',
    fontWeight: '500',
  },
  statusBadge: {
    fontSize: '11px',
    padding: '3px 8px',
    borderRadius: '6px',
    fontWeight: '600',
  },
  deleteBtn: {
    backgroundColor: 'transparent',
    border: '1px solid rgba(239, 68, 68, 0.3)',
    color: '#f87171',
    padding: '4px 10px',
    borderRadius: '6px',
    fontSize: '12px',
    cursor: 'pointer',
  },
  searchForm: {
    display: 'flex',
    gap: '12px',
    marginBottom: '16px',
  },
  searchInput: {
    flex: 1,
    padding: '11px 16px',
    backgroundColor: '#111827',
    border: '1px solid rgba(255, 255, 255, 0.1)',
    borderRadius: '8px',
    color: '#f9fafb',
    fontSize: '14px',
    outline: 'none',
  },
  searchBtn: {
    padding: '11px 20px',
    backgroundColor: '#8b5cf6',
    border: 'none',
    borderRadius: '8px',
    color: '#ffffff',
    fontSize: '14px',
    fontWeight: '600',
    cursor: 'pointer',
  },
  resultsContainer: {
    marginTop: '16px',
  },
  resultsHeader: {
    fontSize: '13px',
    color: '#a78bfa',
    marginBottom: '12px',
    fontWeight: '500',
  },
  emptyResults: {
    color: '#64748b',
    fontSize: '13px',
  },
  resultsGrid: {
    display: 'flex',
    flexDirection: 'column',
    gap: '10px',
  },
  chunkCard: {
    backgroundColor: '#111827',
    border: '1px solid rgba(255, 255, 255, 0.08)',
    borderRadius: '8px',
    padding: '12px 16px',
  },
  chunkMeta: {
    display: 'flex',
    justifyContent: 'space-between',
    fontSize: '12px',
    marginBottom: '6px',
  },
  chunkDocName: {
    color: '#cbd5e1',
    fontWeight: '500',
  },
  chunkScore: {
    color: '#34d399',
    fontWeight: '600',
  },
  chunkText: {
    margin: 0,
    fontSize: '13px',
    color: '#94a3b8',
    lineHeight: 1.5,
  },
};

