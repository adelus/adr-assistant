import { NavLink } from "react-router-dom";
import { useState } from "react";
import { useAuth } from "../contexts/AuthContext";
import { AdminLogin } from "./AdminLogin";
import styles from "./Navigation.module.css";

export function Navigation() {
    const [showLogin, setShowLogin] = useState(false);
    const [menuOpen, setMenuOpen] = useState(false);
    const { isAuthenticated, logout } = useAuth();

    const closeMenu = () => setMenuOpen(false);

    return (
        <>
            {/* Mobile menu toggle button */}
            <button className={styles.menuToggle} onClick={() => setMenuOpen(!menuOpen)} aria-label="Toggle menu">
                {menuOpen ? "✕" : "☰"}
            </button>

            {/* Overlay for mobile */}
            <div className={`${styles.overlay} ${menuOpen ? styles.open : ""}`} onClick={closeMenu} />

            <nav className={`${styles.nav} ${menuOpen ? styles.open : ""}`}>
                <div className={styles.brand}>ADR Assistant</div>

                <NavLink to="/" className={({ isActive }) => (isActive ? styles.active : "")} onClick={closeMenu}>
                    🏠 Home
                </NavLink>
                <NavLink to="/adr/create" className={({ isActive }) => (isActive ? styles.active : "")} onClick={closeMenu}>
                    ➕ Create ADR
                </NavLink>
                <NavLink to="/adr/list" className={({ isActive }) => (isActive ? styles.active : "")} onClick={closeMenu}>
                    📋 My ADRs
                </NavLink>

                {isAuthenticated && (
                    <>
                        <div className={styles.adminDivider}>
                            <span>ADMIN</span>
                        </div>
                        <NavLink to="/adr/manage" className={({ isActive }) => (isActive ? styles.active : "")} onClick={closeMenu}>
                            🛠️ Admin Tools
                        </NavLink>
                    </>
                )}

                <div className={styles.footer}>
                    {isAuthenticated ? (
                        <button onClick={logout} className={styles.authButton}>
                            🔓 Logout
                        </button>
                    ) : (
                        <button onClick={() => setShowLogin(true)} className={styles.authButton}>
                            🔐 Admin
                        </button>
                    )}
                </div>
            </nav>

            {showLogin && <AdminLogin onClose={() => setShowLogin(false)} />}
        </>
    );
}
