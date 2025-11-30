"use client";

import { CopilotChat } from "@copilotkit/react-ui";
import { useCopilotChat } from "@copilotkit/react-core";

export function ChatSidebar() {
    return (
        <div className="h-full w-full flex flex-col border-r border-gray-200 bg-gray-50">
            <div className="p-4 border-b border-gray-200 bg-white">
                <h2 className="text-lg font-semibold text-gray-800">Assistant</h2>
            </div>
            <div className="flex-1 overflow-hidden">
                <CopilotChat
                    instructions="You are a helpful co-creation assistant."
                    labels={{
                        title: "Chat",
                        initial: "Hi! I can help you write a document. What should we write about?",
                    }}
                />
            </div>
        </div>
    );
}
