import React from "react";
import ReactDOM from "react-dom/client";
import { createHashRouter, RouterProvider } from "react-router-dom";
import { I18nextProvider } from "react-i18next";
import { HelmetProvider } from "react-helmet-async";
import { initializeIcons } from "@fluentui/react";
import { MsalProvider } from "@azure/msal-react";
import { AuthenticationResult, EventType, PublicClientApplication } from "@azure/msal-browser";

import "./index.css";

import { Layout } from "./components/Layout";
import { ADRCreate } from "./pages/adr/ADRCreate";
import { ADRList } from "./pages/adr/ADRList";
import { ADRView } from "./pages/adr/ADRView";
import { ADRManage } from "./pages/adr/ADRManage";
import i18next from "./i18n/config";
import { msalConfig, useLogin } from "./authConfig";
import { AuthProvider } from "./contexts/AuthContext";
import { AdminADRList } from "./pages/adr/AdminADRList";
import { AdminADRView } from "./pages/adr/AdminADRView";

initializeIcons();

const router = createHashRouter([
    {
        path: "/",
        element: <Layout />,
        children: [
            {
                index: true,
                element: <ADRCreate />
            },
            {
                path: "adr/create",
                element: <ADRCreate />
            },
            {
                path: "adr/list",
                element: <ADRList />
            },
            {
                path: "adr/view/:id",
                element: <ADRView />
            },
            {
                path: "adr/manage",
                element: <ADRManage />
            },
            {
                path: "admin/adrs",
                element: <AdminADRList />
            },
            {
                path: "admin/adrs/:id",
                element: <AdminADRView />
            },
            {
                path: "qa",
                lazy: () => import("./pages/ask/Ask")
            },
            {
                path: "*",
                lazy: () => import("./pages/NoPage")
            }
        ]
    }
]);

const root = ReactDOM.createRoot(document.getElementById("root") as HTMLElement);

// Bootstrap the app once; conditionally wrap with MsalProvider when login is enabled
(async () => {
    let msalInstance: PublicClientApplication | undefined;

    if (useLogin) {
        msalInstance = new PublicClientApplication(msalConfig);
        try {
            await msalInstance.initialize();

            // Default active account to the first one if none is set
            if (!msalInstance.getActiveAccount() && msalInstance.getAllAccounts().length > 0) {
                msalInstance.setActiveAccount(msalInstance.getAllAccounts()[0]);
            }

            // Keep active account in sync on login success
            msalInstance.addEventCallback(event => {
                if (event.eventType === EventType.LOGIN_SUCCESS && event.payload) {
                    const result = event.payload as AuthenticationResult;
                    if (result.account) {
                        msalInstance!.setActiveAccount(result.account);
                    }
                }
            });
        } catch (e) {
            // Non-fatal: render the app even if MSAL initialization fails
            console.error("MSAL initialize failed", e);
            msalInstance = undefined;
        }
    }

    const appTree = (
        <React.StrictMode>
            <I18nextProvider i18n={i18next}>
                <HelmetProvider>
                    {useLogin && msalInstance ? (
                        <MsalProvider instance={msalInstance}>
                            <AuthProvider>
                                <RouterProvider router={router} />
                            </AuthProvider>
                        </MsalProvider>
                    ) : (
                        <AuthProvider>
                            <RouterProvider router={router} />
                        </AuthProvider>
                    )}
                </HelmetProvider>
            </I18nextProvider>
        </React.StrictMode>
    );

    root.render(appTree);
})();
