import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { getAuthToken } from "../../contexts/AuthContext";
import styles from "../adr/ADRList.module.css"; // Reuse the same styles

interface ADR {
    id: number;
    title: string;
    problem: string;
    status: string;
    created_at: string;
}

export function AdminADRList() {
    const [adrs, setADRs] = useState<ADR[]>([]);
    const [loading, setLoading] = useState(true);
    const navigate = useNavigate();

    useEffect(() => {
        loadADRs();
    }, []);

    const getAuthHeaders = () => {
        const token = getAuthToken();
        return {
            "Content-Type": "application/json",
            ...(token && { Authorization: `Bearer ${token}` })
        };
    };

    const loadADRs = async () => {
        try {
            const response = await fetch("/api/adr/list", {
                headers: getAuthHeaders()
            });
            const data = await response.json();
            setADRs(data.adrs || []);
        } catch (error) {
            console.error("Error loading ADRs:", error);
        } finally {
            setLoading(false);
        }
    };

    const deleteADR = async (id: number, title: string, event: React.MouseEvent) => {
        event.stopPropagation();
        if (!confirm(`Are you sure you want to delete "${title}"?`)) return;

        try {
            const response = await fetch(`/api/adr/${id}`, {
                method: "DELETE",
                headers: getAuthHeaders()
            });

            if (response.ok) {
                loadADRs();
            } else {
                alert("Failed to delete ADR");
            }
        } catch (error) {
            console.error("Error deleting ADR:", error);
        }
    };

    if (loading) {
        return <div className={styles.container}>Loading...</div>;
    }

    return (
        <div className={styles.container}>
            <div className={styles.header}>
                <h1>All ADRs (Admin)</h1>
                <p>
                    Total: {adrs.length} ADR{adrs.length !== 1 ? "s" : ""}
                </p>
            </div>

            {adrs.length === 0 ? (
                <div className={styles.empty}>
                    <p>No ADRs found in the database.</p>
                </div>
            ) : (
                <div className={styles.grid}>
                    {adrs.map(adr => (
                        <div key={adr.id} className={styles.card} onClick={() => navigate(`/admin/adrs/${adr.id}`)}>
                            <div className={styles.cardHeader}>
                                <h3>{adr.title}</h3>
                                <button onClick={e => deleteADR(adr.id, adr.title, e)} className={styles.deleteButton}>
                                    🗑️
                                </button>
                            </div>
                            <p className={styles.problem}>{adr.problem.substring(0, 150)}...</p>
                            <div className={styles.cardFooter}>
                                <span className={styles.status}>{adr.status}</span>
                                <span className={styles.date}>{new Date(adr.created_at).toLocaleDateString()}</span>
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
