import InteractionForm from "../components/InteractionForm";
import AIChat from "../components/AIChat";

function Home() {
  return (
    <div className="app">
      <h1 className="title">AI CRM HCP Module</h1>

      <div className="main-container">

        <div className="left-panel">
          <InteractionForm />
        </div>

        <div className="right-panel">
          <AIChat />
        </div>

      </div>

    </div>
  );
}

export default Home;