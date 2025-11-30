"use client";

import { useCoAgent } from "@copilotkit/react-core";
import ReactMarkdown from "react-markdown";
import { Copy } from "lucide-react";
import { useEffect } from "react";

interface AgentState {
    document: string;
}

export function DocumentView() {
    const { state } = useCoAgent<AgentState>({
        name: "co_creation_agent",
        initialState: {
            document: "",
        },
    });

    useEffect(() => {
        console.log("DocumentView: State updated", state);
    }, [state]);

    const documentContent = state.document;

    const copyToClipboard = () => {
        navigator.clipboard.writeText(documentContent);
    };

    return (
        <div className="h-full w-full flex flex-col bg-white">
            <div className="p-4 border-b border-gray-200 flex justify-between items-center bg-white">
                <h2 className="text-lg font-semibold text-gray-800">Document</h2>
                <button
                    onClick={copyToClipboard}
                    className="flex items-center gap-2 px-3 py-1.5 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-md hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
                >
                    <Copy size={16} />
                    Copy
                </button>
            </div>
            <div className="flex-1 overflow-auto p-8 prose max-w-none">
                {documentContent ? (
                    <ReactMarkdown>{documentContent}</ReactMarkdown>
                ) : (
                    <div className="text-gray-400 text-center mt-20">
                        Start chatting to create a document...
                    </div>
                )}
            </div>
        </div>
    );
}
