function speak(text){
  let msg = new SpeechSynthesisUtterance(text);
  window.speechSynthesis.speak(msg);
}
