(function () {
  "use strict";

  var form = document.getElementById("offert-form");
  if (!form) return;

  var note = document.getElementById("form-note");

  form.addEventListener("submit", function (event) {
    event.preventDefault();

    var name = (form.elements.namedItem("namn") || {}).value || "";
    var email = (form.elements.namedItem("epost") || {}).value || "";
    var message = (form.elements.namedItem("meddelande") || {}).value || "";

    var body =
      "Namn: " +
      name.trim() +
      "\nE-post: " +
      email.trim() +
      "\n\n" +
      message.trim();

    var url =
      "mailto:info@repvvs.ax?subject=" +
      encodeURIComponent("Förfrågan från repvvs.ax") +
      "&body=" +
      encodeURIComponent(body);

    window.location.href = url;

    if (note) {
      note.hidden = false;
    }
  });
})();
