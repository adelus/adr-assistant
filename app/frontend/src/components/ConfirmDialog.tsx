import { useState } from "react";
import styles from "./ConfirmDialog.module.css";

interface ConfirmDialogProps {
    message: string;
    onConfirm: () => void;
    onCancel: () => void;
}

export function ConfirmDialog({ message, onConfirm, onCancel }: ConfirmDialogProps) {
    return (
        <div className={styles.overlay} onClick={onCancel}>
            <div className={styles.dialog} onClick={e => e.stopPropagation()}>
                <p className={styles.message}>{message}</p>
                <div className={styles.buttons}>
                    <button onClick={onCancel} className={styles.cancelButton}>
                        Cancel
                    </button>
                    <button onClick={onConfirm} className={styles.confirmButton}>
                        OK
                    </button>
                </div>
            </div>
        </div>
    );
}
