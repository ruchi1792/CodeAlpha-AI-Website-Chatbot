const API_URL =
  "https://nmm8dvdhnh.execute-api.ap-south-1.amazonaws.com/prod/chat";

async function sendMessage() {
  const input = document.getElementById("message");

  const chat = document.getElementById("chat-box");

  const message = input.value.trim();

  if (message === "") return;

  chat.innerHTML += `<div class="user">${message}</div>`;

  input.value = "";

  const response = await fetch(API_URL, {
    method: "POST",

    headers: {
      "Content-Type": "application/json",
    },

    body: JSON.stringify({
      message: message,
    }),
  });

  const data = await response.json();

  chat.innerHTML += `<div class="bot">${data.answer}</div>`;

  chat.scrollTop = chat.scrollHeight;
}
