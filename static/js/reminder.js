if ("Notification" in window) {
  Notification.requestPermission();
}

setInterval(() => {
  fetch("/pending")
  .then(res => res.json())
  .then(tasks => {
    let now = new Date().toTimeString().slice(0,5);
    tasks.forEach(t => {
      if (t[1] === now) {
        new Notification("SmartDay Reminder", { body: t[0] });
        speak("It's time to " + t[0]);
      }
    });
  });
}, 60000);
