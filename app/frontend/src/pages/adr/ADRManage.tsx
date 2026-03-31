import { useState, useEffect } from "react";
import { getAuthToken } from "../../contexts/AuthContext";
import styles from "./ADRManage.module.css";
import { PatternForm } from "./PatternForm";
import { useNavigate } from "react-router-dom";
import { ConfirmDialog } from "../../components/ConfirmDialog";

interface Pattern {
    id: number;
    name: string;
    description: string;
    pros: string[];
    cons: string[];
    best_for: string;
    tech_stack: string[];
    keywords: string[];
    category: string;
    complexity: string;
}

interface TechStack {
    id: number;
    name: string;
    description: string;
    components: string[];
    use_cases: string;
}

interface NFRTemplate {
    id: number;
    category: string;
    name: string;
    description: string;
    typical_values: string[];
}
interface DBAdR {
    id: number;
    title: string;
    problem: string;
    status: string;
    created_at: string;
}

export function ADRManage() {
    const navigate = useNavigate();
    const [activeTab, setActiveTab] = useState<"patterns" | "tech-stacks" | "nfrs" | "adrs">("patterns");
    const [patterns, setPatterns] = useState<Pattern[]>([]);
    const [techStacks, setTechStacks] = useState<TechStack[]>([]);
    const [nfrs, setNFRs] = useState<NFRTemplate[]>([]);
    const [dbAdrs, setDbAdrs] = useState<DBAdR[]>([]);
    const [loading, setLoading] = useState(true);
    const [showForm, setShowForm] = useState(false);
    const [editingPattern, setEditingPattern] = useState<Pattern | undefined>(undefined);
    const [showConfirm, setShowConfirm] = useState(false);
    const [confirmMessage, setConfirmMessage] = useState("");
    const [deleteAction, setDeleteAction] = useState<(() => void) | null>(null);

    useEffect(() => {
        loadData();
    }, [activeTab]);

    const getAuthHeaders = () => {
        const token = getAuthToken();
        return {
            "Content-Type": "application/json",
            ...(token && { Authorization: `Bearer ${token}` })
        };
    };

    const loadData = async () => {
        setLoading(true);
        try {
            if (activeTab === "patterns") {
                //const response = await fetch("/api/patterns");
                const response = await fetch("/api/patterns", { headers: getAuthHeaders() });
                const data = await response.json();
                setPatterns(data.patterns || []);
            } else if (activeTab === "tech-stacks") {
                //const response = await fetch("/api/tech-stacks");
                const response = await fetch("/api/tech-stacks", { headers: getAuthHeaders() });
                const data = await response.json();
                setTechStacks(data.tech_stacks || []);
            } else if (activeTab === "nfrs") {
                //const response = await fetch("/api/nfr-templates");
                const response = await fetch("/api/nfr-templates", { headers: getAuthHeaders() });
                const data = await response.json();
                setNFRs(data.nfr_templates || []);
            } else if (activeTab === "adrs") {
                const response = await fetch("/api/adr/list", { headers: getAuthHeaders() });
                const data = await response.json();
                setDbAdrs(data.adrs || []);
            }
        } catch (error) {
            console.error("Error loading data:", error);
        } finally {
            setLoading(false);
        }
    };

    const handleDeletePatternClick = (id: number) => {
        setConfirmMessage("Are you sure you want to delete this pattern?");
        setDeleteAction(() => async () => {
            try {
                await fetch(`/api/patterns/${id}`, { method: "DELETE", headers: getAuthHeaders() });
                loadData();
            } catch (error) {
                console.error("Error deleting pattern:", error);
            }
            setShowConfirm(false);
        });
        setShowConfirm(true);
    };

    const handleDeleteAdrClick = (id: number, title: string) => {
        setConfirmMessage(`Are you sure you want to delete "${title}"?`);
        setDeleteAction(() => async () => {
            try {
                const response = await fetch(`/api/adr/${id}`, {
                    method: "DELETE",
                    headers: getAuthHeaders()
                });

                if (response.ok) {
                    loadData();
                } else {
                    alert("Failed to delete ADR");
                }
            } catch (error) {
                console.error("Error deleting ADR:", error);
            }
            setShowConfirm(false);
        });
        setShowConfirm(true);
    };

    const handleAddPattern = () => {
        setEditingPattern(undefined);
        setShowForm(true);
    };

    const handleEditPattern = (pattern: Pattern) => {
        setEditingPattern(pattern);
        setShowForm(true);
    };

    const deleteDbAdr = async (id: number, title: string) => {
        if (!confirm(`Are you sure you want to delete "${title}"?`)) return;

        try {
            const response = await fetch(`/api/adr/${id}`, {
                method: "DELETE",
                headers: getAuthHeaders()
            });

            if (response.ok) {
                loadData();
            } else {
                alert("Failed to delete ADR");
            }
        } catch (error) {
            console.error("Error deleting ADR:", error);
        }
    };

    const handleFormClose = () => {
        setShowForm(false);
        setEditingPattern(undefined);
        loadData();
    };

    const cancelDelete = () => {
        setShowConfirm(false);
        setDeleteAction(null);
        setConfirmMessage("");
    };

    return (
        <div className={styles.container}>
            <h1>Manage Reference Data</h1>
            <div className={styles.tabs}>
                <button className={activeTab === "patterns" ? styles.tabActive : styles.tab} onClick={() => setActiveTab("patterns")}>
                    Architecture Patterns ({patterns.length})
                </button>
                <button className={activeTab === "tech-stacks" ? styles.tabActive : styles.tab} onClick={() => setActiveTab("tech-stacks")}>
                    Tech Stacks ({techStacks.length})
                </button>
                <button className={activeTab === "nfrs" ? styles.tabActive : styles.tab} onClick={() => setActiveTab("nfrs")}>
                    NFR Templates ({nfrs.length})
                </button>
                <button className={activeTab === "adrs" ? styles.tabActive : styles.tab} onClick={() => setActiveTab("adrs")}>
                    All ADRs ({dbAdrs.length})
                </button>
            </div>
            {loading ? (
                <div className={styles.loading}>Loading...</div>
            ) : (
                <>
                    {activeTab === "patterns" && (
                        <div>
                            <div className={styles.header}>
                                <h2>Architecture Patterns</h2>
                                <button onClick={handleAddPattern} className={styles.addButton}>
                                    + Add Pattern
                                </button>
                            </div>

                            <div className={styles.grid}>
                                {patterns.map(pattern => (
                                    <div key={pattern.id} className={styles.card}>
                                        <div className={styles.cardHeader}>
                                            <h3>{pattern.name}</h3>
                                            <div className={styles.badges}>
                                                <span className={styles.badge}>{pattern.category}</span>
                                                <span className={styles.complexity}>{pattern.complexity}</span>
                                            </div>
                                        </div>

                                        <p className={styles.description}>{pattern.description}</p>

                                        <div className={styles.section}>
                                            <strong>Best for:</strong>
                                            <p>{pattern.best_for}</p>
                                        </div>

                                        <div className={styles.section}>
                                            <strong>Keywords:</strong>
                                            <div className={styles.keywords}>
                                                {pattern.keywords.map((kw, idx) => (
                                                    <span key={idx} className={styles.keyword}>
                                                        {kw}
                                                    </span>
                                                ))}
                                            </div>
                                        </div>

                                        <div className={styles.actions}>
                                            <button onClick={() => handleEditPattern(pattern)} className={styles.editButton}>
                                                Edit
                                            </button>
                                            <button onClick={() => handleDeletePatternClick(pattern.id)} className={styles.deleteButton}>
                                                Delete
                                            </button>
                                        </div>
                                    </div>
                                ))}
                            </div>
                        </div>
                    )}

                    {activeTab === "tech-stacks" && (
                        <div>
                            <h2>Tech Stacks</h2>
                            <div className={styles.grid}>
                                {techStacks.map(stack => (
                                    <div key={stack.id} className={styles.card}>
                                        <h3>{stack.name}</h3>
                                        <p className={styles.description}>{stack.description}</p>

                                        <div className={styles.section}>
                                            <strong>Components:</strong>
                                            <div className={styles.keywords}>
                                                {stack.components.map((comp, idx) => (
                                                    <span key={idx} className={styles.keyword}>
                                                        {comp}
                                                    </span>
                                                ))}
                                            </div>
                                        </div>

                                        <div className={styles.section}>
                                            <strong>Use cases:</strong>
                                            <p>{stack.use_cases}</p>
                                        </div>
                                    </div>
                                ))}
                            </div>
                        </div>
                    )}

                    {activeTab === "nfrs" && (
                        <div>
                            <h2>NFR Templates</h2>
                            <div className={styles.grid}>
                                {nfrs.map(nfr => (
                                    <div key={nfr.id} className={styles.card}>
                                        <div className={styles.cardHeader}>
                                            <h3>{nfr.name}</h3>
                                            <span className={styles.badge}>{nfr.category}</span>
                                        </div>

                                        <p className={styles.description}>{nfr.description}</p>

                                        <div className={styles.section}>
                                            <strong>Typical values:</strong>
                                            <ul>
                                                {nfr.typical_values.map((val, idx) => (
                                                    <li key={idx}>{val}</li>
                                                ))}
                                            </ul>
                                        </div>
                                    </div>
                                ))}
                            </div>
                        </div>
                    )}
                    {activeTab === "adrs" && (
                        <div className={styles.content}>
                            <div className={styles.sectionHeader}>
                                <h2>All ADRs</h2>
                                <p>
                                    {dbAdrs.length} ADR{dbAdrs.length !== 1 ? "s" : ""} in database
                                </p>
                            </div>
                            <div className={styles.grid}>
                                {dbAdrs.map(adr => (
                                    <div key={adr.id} className={styles.card}>
                                        <div className={styles.cardHeader}>
                                            <h3>{adr.title}</h3>
                                            <div className={styles.cardActions}>
                                                <button onClick={() => navigate(`/admin/adrs/${adr.id}`)} className={styles.viewButton} title="View ADR">
                                                    👁️
                                                </button>
                                                <button
                                                    onClick={() => handleDeleteAdrClick(adr.id, adr.title)}
                                                    className={styles.deleteButton}
                                                    title="Delete ADR"
                                                >
                                                    🗑️
                                                </button>
                                            </div>
                                        </div>
                                        <p className={styles.problem}>{adr.problem.substring(0, 150)}...</p>
                                        <div className={styles.cardFooter}>
                                            <span className={styles.status}>{adr.status}</span>
                                            <span className={styles.date}>{new Date(adr.created_at).toLocaleDateString()}</span>
                                        </div>
                                    </div>
                                ))}
                            </div>
                        </div>
                    )}
                </>
            )}
            {showForm && <PatternForm pattern={editingPattern} onSave={handleFormClose} onCancel={handleFormClose} />}
            {showConfirm &&
                deleteAction && ( // ← ADD FROM HERE
                    <ConfirmDialog message={confirmMessage} onConfirm={deleteAction} onCancel={cancelDelete} />
                )}{" "}
        </div>
    );
}
