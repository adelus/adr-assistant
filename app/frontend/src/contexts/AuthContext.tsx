import { createContext, useContext, useState, useEffect, ReactNode } from "react";

interface AuthContextType {
    isAuthenticated: boolean;
    login: (password: string) => Promise<boolean>;
    logout: () => void;
    checkAuth: () => Promise<void>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: ReactNode }) {
    const [isAuthenticated, setIsAuthenticated] = useState(false);
    const [token, setToken] = useState<string | null>(localStorage.getItem("adminToken"));

    useEffect(() => {
        if (token) {
            checkAuth();
        }
    }, []);

    const login = async (password: string): Promise<boolean> => {
        try {
            const response = await fetch("/api/auth/login", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ password })
            });

            const data = await response.json();

            if (data.success && data.token) {
                localStorage.setItem("adminToken", data.token);
                setToken(data.token);
                setIsAuthenticated(true);
                return true;
            }

            return false;
        } catch (error) {
            console.error("Login error:", error);
            return false;
        }
    };

    const logout = async () => {
        if (token) {
            try {
                await fetch("/api/auth/logout", {
                    method: "POST",
                    headers: { Authorization: `Bearer ${token}` }
                });
            } catch (error) {
                console.error("Logout error:", error);
            }
        }

        localStorage.removeItem("adminToken");
        setToken(null);
        setIsAuthenticated(false);
    };

    const checkAuth = async () => {
        if (!token) {
            setIsAuthenticated(false);
            return;
        }

        try {
            const response = await fetch("/api/auth/check", {
                headers: { Authorization: `Bearer ${token}` }
            });

            const data = await response.json();
            setIsAuthenticated(data.authenticated);

            if (!data.authenticated) {
                localStorage.removeItem("adminToken");
                setToken(null);
            }
        } catch (error) {
            console.error("Auth check error:", error);
            setIsAuthenticated(false);
        }
    };

    return <AuthContext.Provider value={{ isAuthenticated, login, logout, checkAuth }}>{children}</AuthContext.Provider>;
}

export function useAuth() {
    const context = useContext(AuthContext);
    if (!context) {
        throw new Error("useAuth must be used within AuthProvider");
    }
    return context;
}

export function getAuthToken(): string | null {
    return localStorage.getItem("adminToken");
}
