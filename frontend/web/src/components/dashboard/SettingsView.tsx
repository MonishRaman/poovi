import { useState } from 'react';
import { useAuth } from '../../context/AuthContext';
import { authApi, userApi } from '../../services/api';

export default function SettingsView() {
  const { user, logout } = useAuth();
  const [exporting, setExporting] = useState(false);
  const [exportSuccess, setExportSuccess] = useState(false);

  // Password reset state
  const [resetSent, setResetSent] = useState(false);
  const [resetToken, setResetToken] = useState<string | null>(null);
  const [newPassword, setNewPassword] = useState('');
  const [resetError, setResetError] = useState<string | null>(null);
  const [resetSuccess, setResetSuccess] = useState(false);

  // Danger zone state
  const [showDeleteModal, setShowDeleteModal] = useState(false);
  const [confirmUsername, setConfirmUsername] = useState('');
  const [deleting, setDeleting] = useState(false);
  const [deleteError, setDeleteError] = useState<string | null>(null);

  const handleExportData = async () => {
    try {
      setExporting(true);
      await userApi.exportData();
      setExportSuccess(true);
      setTimeout(() => setExportSuccess(false), 4000);
    } catch (err: any) {
      alert(`Export failed: ${err.message || 'Unknown error'}`);
    } finally {
      setExporting(false);
    }
  };

  const handleRequestPasswordReset = async () => {
    if (!user?.email) return;
    try {
      setResetError(null);
      const res = await authApi.forgotPassword(user.email);
      setResetSent(true);
      if (res.reset_token) {
        setResetToken(res.reset_token);
      }
    } catch (err: any) {
      setResetError(err.message || 'Failed to generate reset link');
    }
  };

  const handleCompleteReset = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!resetToken || !newPassword) return;
    try {
      setResetError(null);
      await authApi.resetPassword(resetToken, newPassword);
      setResetSuccess(true);
      setNewPassword('');
      setTimeout(() => {
        setResetSuccess(false);
        setResetSent(false);
      }, 3000);
    } catch (err: any) {
      setResetError(err.message || 'Failed to reset password');
    }
  };

  const handleDeleteAccount = async () => {
    if (confirmUsername !== user?.username) {
      setDeleteError(`Please type your exact username "${user?.username}" to confirm.`);
      return;
    }

    try {
      setDeleting(true);
      setDeleteError(null);
      await userApi.deleteAccount();
      logout();
    } catch (err: any) {
      setDeleteError(err.message || 'Failed to delete account');
      setDeleting(false);
    }
  };

  return (
    <div style={styles.container}>
      <div style={styles.header}>
        <div>
          <h1 style={styles.title}>System Settings & Privacy</h1>
          <p style={styles.subtitle}>
            Manage your account credentials, data exports, isolation preferences, and privacy controls.
          </p>
        </div>
      </div>

      <div style={styles.content}>
        {/* Account Details */}
        <section style={styles.section}>
          <div style={styles.sectionHeader}>
            <span style={styles.sectionIcon}>👤</span>
            <div>
              <h2 style={styles.sectionTitle}>Account Profile</h2>
              <p style={styles.sectionDesc}>Basic identity linked to your cognitive OS session</p>
            </div>
          </div>
          <div style={styles.card}>
            <div style={styles.fieldGrid}>
              <div style={styles.fieldItem}>
                <label style={styles.fieldLabel}>Full Name</label>
                <div style={styles.fieldValue}>{user?.name}</div>
              </div>
              <div style={styles.fieldItem}>
                <label style={styles.fieldLabel}>Username</label>
                <div style={styles.fieldValue}>@{user?.username}</div>
              </div>
              <div style={styles.fieldItem}>
                <label style={styles.fieldLabel}>Email Address</label>
                <div style={styles.fieldValue}>{user?.email}</div>
              </div>
              <div style={styles.fieldItem}>
                <label style={styles.fieldLabel}>Account Status</label>
                <div style={styles.badgeActive}>Active & Verified</div>
              </div>
            </div>
          </div>
        </section>

        {/* Security & Password */}
        <section style={styles.section}>
          <div style={styles.sectionHeader}>
            <span style={styles.sectionIcon}>🔐</span>
            <div>
              <h2 style={styles.sectionTitle}>Security & Credentials</h2>
              <p style={styles.sectionDesc}>Password reset and session authentication</p>
            </div>
          </div>
          <div style={styles.card}>
            {!resetSent ? (
              <div style={styles.actionRow}>
                <div>
                  <div style={styles.actionTitle}>Change Password</div>
                  <div style={styles.actionSubtitle}>
                    Generate a verified password reset token for {user?.email}
                  </div>
                </div>
                <button style={styles.primaryBtn} onClick={handleRequestPasswordReset}>
                  Request Password Reset
                </button>
              </div>
            ) : (
              <form onSubmit={handleCompleteReset} style={styles.resetForm}>
                <div style={styles.alertSuccess}>
                  Password reset token generated. Set your new secure password below:
                </div>
                {resetError && <div style={styles.alertError}>{resetError}</div>}
                {resetSuccess && <div style={styles.alertSuccess}>Password successfully updated!</div>}
                <div style={styles.inputWrap}>
                  <input
                    type="password"
                    placeholder="Enter new password (min 8 chars)"
                    value={newPassword}
                    onChange={(e) => setNewPassword(e.target.value)}
                    required
                    minLength={8}
                    style={styles.input}
                  />
                  <button type="submit" style={styles.primaryBtn}>
                    Update Password
                  </button>
                  <button
                    type="button"
                    style={styles.secondaryBtn}
                    onClick={() => setResetSent(false)}
                  >
                    Cancel
                  </button>
                </div>
              </form>
            )}
          </div>
        </section>

        {/* Data & GDPR Export */}
        <section style={styles.section}>
          <div style={styles.sectionHeader}>
            <span style={styles.sectionIcon}>📦</span>
            <div>
              <h2 style={styles.sectionTitle}>Data Privacy & GDPR Export</h2>
              <p style={styles.sectionDesc}>
                Full export of your conversations, knowledge base, goals, and cognitive memories
              </p>
            </div>
          </div>
          <div style={styles.card}>
            <div style={styles.actionRow}>
              <div>
                <div style={styles.actionTitle}>Download Complete Data Archive</div>
                <div style={styles.actionSubtitle}>
                  Exports all your user data as a structured, portable JSON file.
                </div>
              </div>
              <button
                style={styles.exportBtn}
                onClick={handleExportData}
                disabled={exporting}
              >
                {exporting ? 'Exporting...' : '📥 Export My Data'}
              </button>
            </div>
            {exportSuccess && (
              <div style={styles.alertSuccess}>
                ✓ Data export package downloaded successfully to your computer.
              </div>
            )}
          </div>
        </section>

        {/* Danger Zone */}
        <section style={styles.section}>
          <div style={styles.sectionHeader}>
            <span style={styles.sectionIcon}>⚠️</span>
            <div>
              <h2 style={{ ...styles.sectionTitle, color: '#f87171' }}>Danger Zone</h2>
              <p style={styles.sectionDesc}>Irreversible account deletion and data wiping</p>
            </div>
          </div>
          <div style={{ ...styles.card, borderColor: 'rgba(239, 68, 68, 0.25)' }}>
            <div style={styles.actionRow}>
              <div>
                <div style={{ ...styles.actionTitle, color: '#fca5a5' }}>Delete Account</div>
                <div style={styles.actionSubtitle}>
                  Permanently wipe your account, uploaded documents, embeddings, vector records, and memories.
                </div>
              </div>
              <button
                style={styles.dangerBtn}
                onClick={() => setShowDeleteModal(true)}
              >
                Delete Account
              </button>
            </div>
          </div>
        </section>
      </div>

      {/* Delete Confirmation Modal */}
      {showDeleteModal && (
        <div style={styles.modalOverlay}>
          <div style={styles.modalContent}>
            <h3 style={styles.modalTitle}>Confirm Account Deletion</h3>
            <p style={styles.modalText}>
              This action <strong>CANNOT</strong> be undone. All your stored files, conversation logs,
              pgvector embeddings, goals, and memories will be permanently wiped from the database and disk.
            </p>
            <p style={styles.modalText}>
              Please type your username <strong style={{ color: '#fff' }}>{user?.username}</strong> to confirm:
            </p>
            <input
              type="text"
              placeholder={user?.username}
              value={confirmUsername}
              onChange={(e) => setConfirmUsername(e.target.value)}
              style={styles.modalInput}
            />
            {deleteError && <div style={styles.alertError}>{deleteError}</div>}
            <div style={styles.modalActions}>
              <button
                style={styles.secondaryBtn}
                onClick={() => {
                  setShowDeleteModal(false);
                  setDeleteError(null);
                  setConfirmUsername('');
                }}
              >
                Cancel
              </button>
              <button
                style={styles.dangerConfirmBtn}
                onClick={handleDeleteAccount}
                disabled={deleting || confirmUsername !== user?.username}
              >
                {deleting ? 'Deleting Account...' : 'Permanently Delete Everything'}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

const styles: Record<string, React.CSSProperties> = {
  container: {
    height: '100%',
    overflowY: 'auto',
    padding: '32px',
    backgroundColor: '#0a0d14',
    color: '#f8fafc',
    display: 'flex',
    flexDirection: 'column',
    gap: '24px',
  },
  header: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    borderBottom: '1px solid rgba(255, 255, 255, 0.08)',
    paddingBottom: '20px',
  },
  title: {
    fontSize: '24px',
    fontWeight: 700,
    letterSpacing: '-0.5px',
    margin: 0,
    background: 'linear-gradient(135deg, #fff, #94a3b8)',
    WebkitBackgroundClip: 'text',
    WebkitTextFillColor: 'transparent',
  },
  subtitle: {
    fontSize: '13px',
    color: '#94a3b8',
    margin: '4px 0 0 0',
  },
  content: {
    display: 'flex',
    flexDirection: 'column',
    gap: '28px',
    maxWidth: '850px',
  },
  section: {
    display: 'flex',
    flexDirection: 'column',
    gap: '12px',
  },
  sectionHeader: {
    display: 'flex',
    alignItems: 'center',
    gap: '10px',
  },
  sectionIcon: {
    fontSize: '18px',
  },
  sectionTitle: {
    fontSize: '16px',
    fontWeight: 600,
    margin: 0,
    color: '#e2e8f0',
  },
  sectionDesc: {
    fontSize: '12px',
    color: '#64748b',
    margin: '2px 0 0 0',
  },
  card: {
    backgroundColor: 'rgba(255, 255, 255, 0.03)',
    border: '1px solid rgba(255, 255, 255, 0.08)',
    borderRadius: '12px',
    padding: '20px',
  },
  fieldGrid: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
    gap: '16px',
  },
  fieldItem: {
    display: 'flex',
    flexDirection: 'column',
    gap: '4px',
  },
  fieldLabel: {
    fontSize: '11px',
    fontWeight: 500,
    textTransform: 'uppercase',
    letterSpacing: '0.5px',
    color: '#64748b',
  },
  fieldValue: {
    fontSize: '14px',
    fontWeight: 500,
    color: '#f1f5f9',
  },
  badgeActive: {
    display: 'inline-block',
    fontSize: '12px',
    fontWeight: 600,
    color: '#34d399',
    backgroundColor: 'rgba(52, 211, 153, 0.1)',
    padding: '2px 8px',
    borderRadius: '6px',
    width: 'fit-content',
  },
  actionRow: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    gap: '16px',
    flexWrap: 'wrap',
  },
  actionTitle: {
    fontSize: '14px',
    fontWeight: 600,
    color: '#f1f5f9',
  },
  actionSubtitle: {
    fontSize: '12px',
    color: '#64748b',
    marginTop: '2px',
  },
  primaryBtn: {
    padding: '8px 16px',
    backgroundColor: '#3b82f6',
    color: '#fff',
    border: 'none',
    borderRadius: '8px',
    fontSize: '13px',
    fontWeight: 500,
    cursor: 'pointer',
    transition: 'background 0.2s',
  },
  secondaryBtn: {
    padding: '8px 16px',
    backgroundColor: 'rgba(255, 255, 255, 0.06)',
    color: '#cbd5e1',
    border: '1px solid rgba(255, 255, 255, 0.1)',
    borderRadius: '8px',
    fontSize: '13px',
    fontWeight: 500,
    cursor: 'pointer',
  },
  exportBtn: {
    padding: '8px 16px',
    backgroundColor: '#10b981',
    color: '#fff',
    border: 'none',
    borderRadius: '8px',
    fontSize: '13px',
    fontWeight: 500,
    cursor: 'pointer',
  },
  dangerBtn: {
    padding: '8px 16px',
    backgroundColor: 'rgba(239, 68, 68, 0.15)',
    color: '#f87171',
    border: '1px solid rgba(239, 68, 68, 0.3)',
    borderRadius: '8px',
    fontSize: '13px',
    fontWeight: 500,
    cursor: 'pointer',
  },
  dangerConfirmBtn: {
    padding: '10px 18px',
    backgroundColor: '#ef4444',
    color: '#fff',
    border: 'none',
    borderRadius: '8px',
    fontSize: '13px',
    fontWeight: 600,
    cursor: 'pointer',
  },
  resetForm: {
    display: 'flex',
    flexDirection: 'column',
    gap: '12px',
  },
  inputWrap: {
    display: 'flex',
    gap: '8px',
    alignItems: 'center',
  },
  input: {
    flex: 1,
    padding: '8px 12px',
    backgroundColor: 'rgba(255, 255, 255, 0.05)',
    border: '1px solid rgba(255, 255, 255, 0.15)',
    borderRadius: '8px',
    color: '#fff',
    fontSize: '13px',
    outline: 'none',
  },
  alertSuccess: {
    padding: '10px 14px',
    backgroundColor: 'rgba(16, 185, 129, 0.1)',
    border: '1px solid rgba(16, 185, 129, 0.25)',
    borderRadius: '8px',
    color: '#34d399',
    fontSize: '12px',
  },
  alertError: {
    padding: '10px 14px',
    backgroundColor: 'rgba(239, 68, 68, 0.1)',
    border: '1px solid rgba(239, 68, 68, 0.25)',
    borderRadius: '8px',
    color: '#f87171',
    fontSize: '12px',
  },
  modalOverlay: {
    position: 'fixed',
    top: 0,
    left: 0,
    right: 0,
    bottom: 0,
    backgroundColor: 'rgba(0, 0, 0, 0.75)',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    zIndex: 9999,
    padding: '16px',
  },
  modalContent: {
    backgroundColor: '#111827',
    border: '1px solid rgba(239, 68, 68, 0.4)',
    borderRadius: '14px',
    padding: '24px',
    maxWidth: '480px',
    width: '100%',
    display: 'flex',
    flexDirection: 'column',
    gap: '14px',
  },
  modalTitle: {
    fontSize: '18px',
    fontWeight: 700,
    color: '#f87171',
    margin: 0,
  },
  modalText: {
    fontSize: '13px',
    color: '#cbd5e1',
    lineHeight: 1.5,
    margin: 0,
  },
  modalInput: {
    padding: '10px 14px',
    backgroundColor: 'rgba(255, 255, 255, 0.05)',
    border: '1px solid rgba(239, 68, 68, 0.3)',
    borderRadius: '8px',
    color: '#fff',
    fontSize: '13px',
    outline: 'none',
  },
  modalActions: {
    display: 'flex',
    justifyContent: 'flex-end',
    gap: '10px',
    marginTop: '6px',
  },
};

