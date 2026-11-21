import React, { useState, useEffect } from 'react';
import { goalsApi, plannerApi, type Goal } from '../../services/api';

export default function GoalsView() {
  const [goals, setGoals] = useState<Goal[]>([]);
  const [plans, setPlans] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  // New Goal modal/form
  const [showCreateForm, setShowCreateForm] = useState(false);
  const [newTitle, setNewTitle] = useState('');
  const [newDescription, setNewDescription] = useState('');
  const [newCategory, setNewCategory] = useState('Career');
  const [newPriority, setNewPriority] = useState('high');
  const [newTargetDate, setNewTargetDate] = useState('');
  const [creating, setCreating] = useState(false);

  // Plan generation state
  const [generatingPlanId, setGeneratingPlanId] = useState<string | null>(null);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      setLoading(true);
      const [goalsList, plansList] = await Promise.all([
        goalsApi.list(),
        plannerApi.listPlans().catch(() => []),
      ]);
      setGoals(goalsList);
      setPlans(plansList);
    } catch (err) {
      console.error('Failed to load goals or plans:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleCreateGoal = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newTitle.trim()) return;

    setCreating(true);
    try {
      await goalsApi.create({
        title: newTitle.trim(),
        description: newDescription.trim() || undefined,
        category: newCategory,
        priority: newPriority,
        target_date: newTargetDate || undefined,
      });
      setNewTitle('');
      setNewDescription('');
      setShowCreateForm(false);
      await loadData();
    } catch (err: any) {
      alert(`Failed to create goal: ${err.message}`);
    } finally {
      setCreating(false);
    }
  };

  const handleDeleteGoal = async (goalId: string, title: string) => {
    if (!window.confirm(`Delete goal "${title}"?`)) return;
    try {
      await goalsApi.delete(goalId);
      await loadData();
    } catch (err: any) {
      alert(`Failed to delete goal: ${err.message}`);
    }
  };

  const handleGeneratePlan = async (goalId: string) => {
    setGeneratingPlanId(goalId);
    try {
      await plannerApi.generatePlan(goalId);
      await loadData();
    } catch (err: any) {
      alert(`AI Plan generation failed: ${err.message}`);
    } finally {
      setGeneratingPlanId(null);
    }
  };

  const handleToggleTask = async (taskId: string, currentCompleted: boolean) => {
    try {
      await plannerApi.updateTask(taskId, { completed: !currentCompleted });
      await loadData();
    } catch (err: any) {
      alert(`Failed to update task: ${err.message}`);
    }
  };

  const getGoalPlan = (goalId: string) => {
    return plans.find((p) => p.goal_id === goalId);
  };

  return (
    <div style={styles.container}>
      <div style={styles.header}>
        <div>
          <h1 style={styles.title}>Goals & Strategic Planner</h1>
          <p style={styles.subtitle}>
            Set high-level objectives. Poovi's Planner Engine breaks them down into milestones,
            actionable tasks, and proactive execution plans.
          </p>
        </div>
        <button
          style={styles.newGoalBtn}
          onClick={() => setShowCreateForm(!showCreateForm)}
        >
          {showCreateForm ? 'Cancel' : '+ New Goal'}
        </button>
      </div>

      {/* Goal creation form */}
      {showCreateForm && (
        <form onSubmit={handleCreateGoal} style={styles.createCard}>
          <h3 style={styles.createTitle}>Define a New Goal</h3>
          <div style={styles.formGrid}>
            <div style={styles.formGroup}>
              <label style={styles.label}>Goal Title *</label>
              <input
                type="text"
                placeholder="e.g. Master Distributed Systems and Operating Systems"
                value={newTitle}
                onChange={(e) => setNewTitle(e.target.value)}
                style={styles.input}
                required
              />
            </div>

            <div style={styles.formGroup}>
              <label style={styles.label}>Category</label>
              <select
                value={newCategory}
                onChange={(e) => setNewCategory(e.target.value)}
                style={styles.input}
              >
                <option value="Career">Career & Tech</option>
                <option value="Learning">Learning & Study</option>
                <option value="Personal">Personal Growth</option>
                <option value="Health">Health & Wellness</option>
                <option value="Projects">Side Projects</option>
              </select>
            </div>

            <div style={styles.formGroup}>
              <label style={styles.label}>Priority</label>
              <select
                value={newPriority}
                onChange={(e) => setNewPriority(e.target.value)}
                style={styles.input}
              >
                <option value="high">High Priority</option>
                <option value="medium">Medium Priority</option>
                <option value="low">Low Priority</option>
              </select>
            </div>

            <div style={styles.formGroup}>
              <label style={styles.label}>Target Completion Date</label>
              <input
                type="date"
                value={newTargetDate}
                onChange={(e) => setNewTargetDate(e.target.value)}
                style={styles.input}
              />
            </div>
          </div>

          <div style={styles.formGroup}>
            <label style={styles.label}>Description & Desired Outcomes</label>
            <textarea
              placeholder="What specific skills or milestones define success for this goal?"
              value={newDescription}
              onChange={(e) => setNewDescription(e.target.value)}
              style={{ ...styles.input, minHeight: '60px' }}
            />
          </div>

          <div style={styles.formActions}>
            <button
              type="submit"
              disabled={creating}
              style={{ ...styles.submitBtn, opacity: creating ? 0.6 : 1 }}
            >
              {creating ? 'Saving...' : 'Create Goal'}
            </button>
          </div>
        </form>
      )}

      {/* Goals List */}
      <div style={styles.listContainer}>
        {loading ? (
          <div style={styles.emptyState}>Loading goals and action plans...</div>
        ) : goals.length === 0 ? (
          <div style={styles.emptyState}>
            No goals created yet. Click "+ New Goal" above to define your first objective!
          </div>
        ) : (
          goals.map((goal) => {
            const plan = getGoalPlan(goal.id);
            const isGenerating = generatingPlanId === goal.id;

            return (
              <div key={goal.id} style={styles.goalCard}>
                <div style={styles.goalHeader}>
                  <div style={{ flex: 1 }}>
                    <div style={styles.tagsRow}>
                      <span style={styles.categoryBadge}>{goal.category || 'General'}</span>
                      <span
                        style={{
                          ...styles.priorityBadge,
                          backgroundColor:
                            goal.priority === 'high'
                              ? 'rgba(239, 68, 68, 0.15)'
                              : 'rgba(59, 130, 246, 0.15)',
                          color: goal.priority === 'high' ? '#f87171' : '#60a5fa',
                        }}
                      >
                        {(goal.priority || 'medium').toUpperCase()}
                      </span>
                      {goal.target_date && (
                        <span style={styles.dateBadge}>
                          📅 Target: {new Date(goal.target_date).toLocaleDateString()}
                        </span>
                      )}
                    </div>
                    <h2 style={styles.goalTitle}>{goal.title}</h2>
                    {goal.description && <p style={styles.goalDesc}>{goal.description}</p>}
                  </div>

                  <div style={styles.actionCol}>
                    <button
                      style={styles.planBtn}
                      onClick={() => handleGeneratePlan(goal.id)}
                      disabled={isGenerating}
                    >
                      {isGenerating ? '⚡ AI Planning...' : '🧠 Generate AI Plan'}
                    </button>
                    <button
                      style={styles.deleteGoalBtn}
                      onClick={() => handleDeleteGoal(goal.id, goal.title)}
                      title="Delete Goal"
                    >
                      Delete Goal
                    </button>
                  </div>
                </div>

                {/* Milestones and Tasks breakdown if plan exists */}
                {plan && (
                  <div style={styles.planContainer}>
                    <div style={styles.planHeader}>
                      <span style={styles.planTitle}>
                        📋 Strategic Execution Plan: {plan.title || 'Goal Roadmap'}
                      </span>
                    </div>

                    {plan.milestones && plan.milestones.length > 0 && (
                      <div style={styles.milestoneList}>
                        {plan.milestones.map((m: any, mIdx: number) => (
                          <div key={mIdx} style={styles.milestoneItem}>
                            <div style={styles.milestoneTop}>
                              <span style={styles.milestoneIndex}>M{mIdx + 1}</span>
                              <span style={styles.milestoneName}>
                                {m.title || m.name}
                              </span>
                              <span style={styles.milestoneStatus}>
                                {m.status || 'Pending'}
                              </span>
                            </div>

                            {/* Tasks within this milestone */}
                            {m.tasks && m.tasks.length > 0 && (
                              <div style={styles.taskList}>
                                {m.tasks.map((t: any, tIdx: number) => (
                                  <div
                                    key={tIdx}
                                    style={{
                                      ...styles.taskItem,
                                      cursor: 'pointer',
                                    }}
                                    onClick={() => handleToggleTask(t.id, t.completed)}
                                    title="Click to toggle status"
                                  >
                                    <span
                                      style={{
                                        ...styles.taskCheck,
                                        color: t.completed ? '#10b981' : '#8b5cf6',
                                      }}
                                    >
                                      {t.completed ? '☑' : '☐'}
                                    </span>
                                    <span
                                      style={{
                                        ...styles.taskTitle,
                                        textDecoration: t.completed ? 'line-through' : 'none',
                                        color: t.completed ? '#64748b' : '#cbd5e1',
                                      }}
                                    >
                                      {t.title}
                                    </span>
                                    {t.estimated_hours && (
                                      <span style={styles.taskHours}>
                                        ~{t.estimated_hours}h
                                      </span>
                                    )}
                                  </div>
                                ))}
                              </div>
                            )}
                          </div>
                        ))}
                      </div>
                    )}
                  </div>
                )}
              </div>
            );
          })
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
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: '28px',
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
    maxWidth: '650px',
    lineHeight: 1.5,
  },
  newGoalBtn: {
    backgroundColor: '#8b5cf6',
    border: 'none',
    color: '#ffffff',
    padding: '10px 18px',
    borderRadius: '8px',
    fontSize: '14px',
    fontWeight: '600',
    cursor: 'pointer',
    boxShadow: '0 4px 12px rgba(139, 92, 246, 0.3)',
  },
  createCard: {
    backgroundColor: '#111827',
    border: '1px solid rgba(255, 255, 255, 0.1)',
    borderRadius: '12px',
    padding: '24px',
    marginBottom: '28px',
  },
  createTitle: {
    fontSize: '16px',
    fontWeight: '600',
    color: '#f9fafb',
    margin: '0 0 16px 0',
  },
  formGrid: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))',
    gap: '16px',
    marginBottom: '16px',
  },
  formGroup: {
    display: 'flex',
    flexDirection: 'column',
    gap: '6px',
  },
  label: {
    fontSize: '12px',
    fontWeight: '500',
    color: '#cbd5e1',
  },
  input: {
    padding: '10px 14px',
    backgroundColor: '#1e293b',
    border: '1px solid rgba(255, 255, 255, 0.1)',
    borderRadius: '8px',
    color: '#f9fafb',
    fontSize: '14px',
    outline: 'none',
  },
  formActions: {
    marginTop: '16px',
    display: 'flex',
    justifyContent: 'flex-end',
  },
  submitBtn: {
    backgroundColor: '#8b5cf6',
    border: 'none',
    color: '#ffffff',
    padding: '10px 20px',
    borderRadius: '8px',
    fontSize: '14px',
    fontWeight: '600',
    cursor: 'pointer',
  },
  listContainer: {
    display: 'flex',
    flexDirection: 'column',
    gap: '20px',
  },
  emptyState: {
    backgroundColor: '#111827',
    border: '1px solid rgba(255, 255, 255, 0.08)',
    borderRadius: '10px',
    padding: '36px',
    textAlign: 'center',
    color: '#94a3b8',
    fontSize: '14px',
  },
  goalCard: {
    backgroundColor: '#111827',
    border: '1px solid rgba(255, 255, 255, 0.08)',
    borderRadius: '14px',
    padding: '24px',
  },
  goalHeader: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'flex-start',
    gap: '16px',
  },
  tagsRow: {
    display: 'flex',
    alignItems: 'center',
    gap: '8px',
    marginBottom: '8px',
  },
  categoryBadge: {
    fontSize: '11px',
    padding: '3px 8px',
    backgroundColor: 'rgba(255, 255, 255, 0.08)',
    borderRadius: '4px',
    color: '#cbd5e1',
  },
  priorityBadge: {
    fontSize: '11px',
    padding: '3px 8px',
    borderRadius: '4px',
    fontWeight: '600',
  },
  dateBadge: {
    fontSize: '11px',
    color: '#94a3b8',
  },
  goalTitle: {
    fontSize: '18px',
    fontWeight: '600',
    color: '#f9fafb',
    margin: '0 0 6px 0',
  },
  goalDesc: {
    fontSize: '13px',
    color: '#94a3b8',
    margin: 0,
    lineHeight: 1.5,
  },
  actionCol: {
    display: 'flex',
    flexDirection: 'column',
    alignItems: 'flex-end',
    gap: '8px',
  },
  planBtn: {
    backgroundColor: 'rgba(139, 92, 246, 0.15)',
    border: '1px solid rgba(139, 92, 246, 0.4)',
    color: '#c084fc',
    padding: '8px 14px',
    borderRadius: '8px',
    fontSize: '13px',
    fontWeight: '500',
    cursor: 'pointer',
    whiteSpace: 'nowrap',
    transition: 'all 0.15s ease',
  },
  deleteGoalBtn: {
    backgroundColor: 'transparent',
    border: '1px solid rgba(239, 68, 68, 0.3)',
    color: '#f87171',
    padding: '5px 10px',
    borderRadius: '6px',
    fontSize: '11px',
    cursor: 'pointer',
  },
  planContainer: {
    marginTop: '20px',
    borderTop: '1px solid rgba(255, 255, 255, 0.08)',
    paddingTop: '16px',
  },
  planHeader: {
    marginBottom: '14px',
  },
  planTitle: {
    fontSize: '14px',
    fontWeight: '600',
    color: '#a78bfa',
  },
  milestoneList: {
    display: 'flex',
    flexDirection: 'column',
    gap: '12px',
  },
  milestoneItem: {
    backgroundColor: '#1e293b',
    border: '1px solid rgba(255, 255, 255, 0.06)',
    borderRadius: '8px',
    padding: '12px 14px',
  },
  milestoneTop: {
    display: 'flex',
    alignItems: 'center',
    gap: '10px',
    fontSize: '13px',
    fontWeight: '500',
  },
  milestoneIndex: {
    backgroundColor: '#8b5cf6',
    color: '#ffffff',
    fontSize: '10px',
    fontWeight: '700',
    padding: '2px 6px',
    borderRadius: '4px',
  },
  milestoneName: {
    color: '#f9fafb',
    flex: 1,
  },
  milestoneStatus: {
    fontSize: '11px',
    color: '#94a3b8',
  },
  taskList: {
    marginTop: '8px',
    paddingLeft: '28px',
    display: 'flex',
    flexDirection: 'column',
    gap: '4px',
  },
  taskItem: {
    display: 'flex',
    alignItems: 'center',
    gap: '8px',
    fontSize: '12px',
    color: '#cbd5e1',
    padding: '4px 6px',
    borderRadius: '4px',
    transition: 'background-color 0.15s ease',
  },
  taskCheck: {
    fontSize: '14px',
  },
  taskTitle: {
    flex: 1,
  },
  taskHours: {
    color: '#64748b',
    fontSize: '11px',
  },
};
