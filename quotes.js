// Rotating quotes: one is picked at random every time a page loads.
(function () {
  var quotes = [
    {
      text: "Our youth now love luxury. They have bad manners, contempt for " +
            "authority; they show disrespect for their elders and love chatter " +
            "in place of exercise; they [...] tyrannize their teachers.",
      author: "Socrates (469–399 B.C.)"
    },
    {
      text: "No problem is too small or too trivial if we can really do something about it.",
      author: "Richard Feynman"
    },
    {
      text: "When dealing with bean counters, you have to give them beans to count",
      author: "Anonymous"
    },
    {
      text: "Success is not final, failure is not fatal: it is the courage to continue that counts",
      author: "Winston Churchill"
    },
    {
      text: "Blessed is the man who, having nothing to say, abstains from giving " +
            "us wordy evidence of the fact.",
      author: "George Eliot"
    },
    {
      text: "An expert is a person who has made all the mistakes that can be made in a very narrow field.",
      author: "Niels Bohr"
    },
    {
      text: "Isn't it enough to see that a garden is beautiful without having to " +
            "believe that there are fairies at the bottom of it too?",
      author: "Douglas Adams"
    }
  ];
  var el = document.getElementById("quote");
  if (el) {
    var q = quotes[Math.floor(Math.random() * quotes.length)];
    el.innerHTML = "\u201C" + q.text + "\u201D" +
      '<span class="quote-author">-- ' + q.author + "</span>";
  }
})();
