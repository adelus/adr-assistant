import { getAuthToken } from "../contexts/AuthContext";

export async function authenticatedFetch(url: string, options: RequestInit = {}) {
    const token = getAuthToken();

    const headers = {
        ...options.headers,
        ...(token ? { Authorization: `Bearer ${token}` } : {})
    };

    return fetch(url, { ...options, headers });
}
