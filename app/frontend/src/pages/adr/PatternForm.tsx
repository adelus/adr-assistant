import { useState, useEffect } from "react";
import { getAuthToken } from "../../contexts/AuthContext";
import styles from "./PatternForm.module.css";

interface Pattern {
    id?: number;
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

interface PatternFormProps {
    pattern?: Pattern;
    onSave: () => void;
    onCancel: () => void;
}

export function PatternForm({ pattern, onSave, onCancel }: PatternFormProps) {
    const [formData, setFormData] = useState<Pattern>({
        name: "",
        description: "",
        pros: [],
        cons: [],
        best_for: "",
        tech_stack: [],
        keywords: [],
        category: "Architecture Style",
        complexity: "Medium"
    });

    const [prosText, setProsText] = useState("");
    const [consText, setConsText] = useState("");
    const [techStackText, setTechStackText] = useState("");
    const [keywordsText, setKeywordsText] = useState("");

    useEffect(() => {
        if (pattern) {
            setFormData(pattern);
            setProsText(pattern.pros.join("\n"));
            setConsText(pattern.cons.join("\n"));
            setTechStackText(pattern.tech_stack.join(", "));
            setKeywordsText(pattern.keywords.join(", "));
        }
    }, [pattern]);
    const getAuthHeaders = () => {
        const token = getAuthToken();
        return {
            "Content-Type": "application/json",
            ...(token && { Authorization: `Bearer ${token}` })
        };
    };

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();

        const data = {
            ...formData,
            pros: prosText.split("\n").filter(p => p.trim()),
            cons: consText.split("\n").filter(c => c.trim()),
            tech_stack: techStackText
                .split(",")
                .map(t => t.trim())
                .filter(t => t),
            keywords: keywordsText
                .split(",")
                .map(k => k.trim())
                .filter(k => k)
        };

        try {
            const url = pattern?.id ? `/api/patterns/${pattern.id}` : "/api/patterns";
            const method = pattern?.id ? "PUT" : "POST";

            const response = await fetch(url, {
                method,
                //headers: { "Content-Type": "application/json" },
                headers: getAuthHeaders(),
                body: JSON.stringify(data)
            });

            if (response.ok) {
                onSave();
            }
        } catch (error) {
            console.error("Error saving pattern:", error);
            alert("Failed to save pattern");
        }
    };

    return (
        <div className={styles.overlay}>
            <div className={styles.modal}>
                <div className={styles.header}>
                    <h2>{pattern?.id ? "Edit Pattern" : "Add New Pattern"}</h2>
                    <button onClick={onCancel} className={styles.closeButton}>
                        ✕
                    </button>
                </div>

                <form onSubmit={handleSubmit} className={styles.form}>
                    <div className={styles.field}>
                        <label>Name *</label>
                        <input type="text" value={formData.name} onChange={e => setFormData({ ...formData, name: e.target.value })} required />
                    </div>

                    <div className={styles.field}>
                        <label>Description *</label>
                        <textarea value={formData.description} onChange={e => setFormData({ ...formData, description: e.target.value })} rows={3} required />
                    </div>

                    <div className={styles.row}>
                        <div className={styles.field}>
                            <label>Category *</label>
                            <select value={formData.category} onChange={e => setFormData({ ...formData, category: e.target.value })}>
                                <option>Architecture Style</option>
                                <option>Integration Pattern</option>
                                <option>Processing Pattern</option>
                                <option>Architecture Pattern</option>
                            </select>
                        </div>

                        <div className={styles.field}>
                            <label>Complexity *</label>
                            <select value={formData.complexity} onChange={e => setFormData({ ...formData, complexity: e.target.value })}>
                                <option>Low</option>
                                <option>Medium</option>
                                <option>High</option>
                            </select>
                        </div>
                    </div>

                    <div className={styles.field}>
                        <label>Best For *</label>
                        <input
                            type="text"
                            value={formData.best_for}
                            onChange={e => setFormData({ ...formData, best_for: e.target.value })}
                            placeholder="e.g., Large applications, multiple teams"
                            required
                        />
                    </div>

                    <div className={styles.field}>
                        <label>Pros (one per line) *</label>
                        <textarea
                            value={prosText}
                            onChange={e => setProsText(e.target.value)}
                            rows={4}
                            placeholder="Independent deployment&#10;Technology flexibility&#10;Scalability"
                            required
                        />
                    </div>

                    <div className={styles.field}>
                        <label>Cons (one per line) *</label>
                        <textarea
                            value={consText}
                            onChange={e => setConsText(e.target.value)}
                            rows={4}
                            placeholder="Increased complexity&#10;Distributed system challenges"
                            required
                        />
                    </div>

                    <div className={styles.field}>
                        <label>Tech Stack (comma-separated)</label>
                        <input
                            type="text"
                            value={techStackText}
                            onChange={e => setTechStackText(e.target.value)}
                            placeholder="Docker, Kubernetes, Service Mesh"
                        />
                    </div>

                    <div className={styles.field}>
                        <label>Keywords (comma-separated) *</label>
                        <input
                            type="text"
                            value={keywordsText}
                            onChange={e => setKeywordsText(e.target.value)}
                            placeholder="microservices, distributed, containers"
                            required
                        />
                    </div>

                    <div className={styles.actions}>
                        <button type="button" onClick={onCancel} className={styles.cancelButton}>
                            Cancel
                        </button>
                        <button type="submit" className={styles.saveButton}>
                            {pattern?.id ? "Update Pattern" : "Add Pattern"}
                        </button>
                    </div>
                </form>
            </div>
        </div>
    );
}
