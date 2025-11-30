import { ChatSidebar } from "@/components/ChatSidebar";
import { DocumentView } from "@/components/DocumentView";

export default function Home() {
  return (
    <div className="flex h-screen w-screen overflow-hidden">
      <div className="w-1/3 min-w-[300px] max-w-[500px] h-full">
        <ChatSidebar />
      </div>
      <div className="flex-1 h-full">
        <DocumentView />
      </div>
    </div>
  );
}
