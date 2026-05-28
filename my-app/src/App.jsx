import React from "react";

function App() {
  const [subscriptionUrl, setSubscriptionUrl] = React.useState(null);

  React.useEffect(() => {
    const urlParams = new URLSearchParams(window.location.search);
    const directParam = urlParams.get("subscription_url");

    setSubscriptionUrl(directParam);
  }, []);

  return (
    <div>
      <h1>Мое Mini App - {subscriptionUrl}</h1>
    </div>
  );
}

export default App;
