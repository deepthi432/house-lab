window.addEventListener("load", async () => {
  const box = document.querySelector("#login");
  const account = document.querySelector("#account");
  const estimate = document.querySelector("#estimate");

  try {
    await Clerk.load({
      ui: {
        ClerkUI: window.__internal_ClerkUICtor
      }
    });

    if (Clerk.user) {
      Clerk.mountUserButton(account);
      estimate.hidden = false;
    } else {
      Clerk.mountSignIn(box);
    }

  } catch (error) {
    console.error("Clerk initialization failed:", error);
    box.textContent = "Sign-in unavailable. Check Clerk configuration.";
  }
});