import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import styles from "./ADRList.module.css";
import { authenticatedFetch } from "../../utils/api";
import { ConfirmDialog } from "../../components/ConfirmDialog";

interface ADR {
    id: number;
    title: string;
    problem: string;
    status: string;
    created_at: string;
}

export function ADRList() {
    const [adrs, setADRs] = useState<ADR[]>([]);
    const [loading, setLoading] = useState(true);
    const [showConfirm, setShowConfirm] = useState(false);
    const [deleteTarget, setDeleteTarget] = useState<{ id: number; title: string } | null>(null);
    const navigate = useNavigate();

    useEffect(() => {
        loadLocalADRs();
    }, []);

    const loadLocalADRs = async () => {
        try {
            const stored = localStorage.getItem("adrs");
            if (stored) {
                const parsed = JSON.parse(stored);
                setADRs(parsed || []);
            }
        } catch (error) {
            console.error("Error loading ADRs from localStorage:", error);
        } finally {
            setLoading(false);
        }
    };

    const handleDeleteClick = (id: number, title: string, event: React.MouseEvent) => {
        event.stopPropagation();
        setDeleteTarget({ id, title });
        setShowConfirm(true);
    };

    const confirmDelete = () => {
        if (!deleteTarget) return;

        try {
            const stored = localStorage.getItem("adrs");
            if (stored) {
                const adrs = JSON.parse(stored);
                const filtered = adrs.filter((adr: ADR) => adr.id !== deleteTarget.id);
                localStorage.setItem("adrs", JSON.stringify(filtered));
                setADRs(filtered);
            }
        } catch (error) {
            console.error("Error deleting ADR:", error);
        }

        setShowConfirm(false);
        setDeleteTarget(null);
    };

    const cancelDelete = () => {
        setShowConfirm(false);
        setDeleteTarget(null);
    };

    if (loading) {
        return <div className={styles.loading}>Loading ADRs...</div>;
    }

    return (
        <div className={styles.container}>
            <div className={styles.header}>
                <h1>My Architecture Decision Records</h1>
            </div>

            {adrs.length === 0 ? (
                <div className={styles.empty}>
                    <div className={styles.emptyIcon}>📋</div>
                    <h3>No ADRs yet</h3>
                    <p>Create your first Architecture Decision Record to get started</p>
                    <button onClick={() => navigate("/adr/create")} className={styles.createButton}>
                        Create First ADR
                    </button>
                </div>
            ) : (
                <div className={styles.grid}>
                    {adrs.map(adr => (
                        <div key={adr.id} className={styles.card} onClick={() => navigate(`/adr/view/${adr.id}`)}>
                            <div className={styles.cardHeader}>
                                <h3 className={styles.cardTitle}>{adr.title}</h3>
                            </div>

                            <p className={styles.cardProblem}>{adr.problem}</p>

                            <div className={styles.cardMeta}>
                                <span className={styles.status}>{adr.status}</span>
                                <span className={styles.date}>{new Date(adr.created_at).toLocaleDateString()}</span>
                                <button onClick={e => handleDeleteClick(adr.id, adr.title, e)} className={styles.deleteButton} title="Delete ADR">
                                    🗑️
                                </button>
                            </div>
                        </div>
                    ))}
                    <div
                        style={{
                            backgroundColor: "#fff3cd",
                            border: "1px solid #ffc107",
                            borderRadius: "4px",
                            padding: "12px",
                            marginBottom: "16px",
                            fontSize: "14px"
                        }}
                    >
                        ℹ️ <strong>Note:</strong> These ADRs are saved locally in your browser. They will be deleted if you clear your browser data, use a
                        different browser, or access this site from another device.
                    </div>
                </div>
            )}
            {showConfirm &&
                deleteTarget && ( // ← ADD FROM HERE
                    <ConfirmDialog message={`Are you sure you want to delete "${deleteTarget.title}"?`} onConfirm={confirmDelete} onCancel={cancelDelete} />
                )}
        </div>
    );
}
