function getSettings() {
    const username = document.getElementById("username").value;
    const assistantName = document.getElementById("assistant_name").value;
    const assistantPersonality = document.getElementById("assistant_personality").value;
    const model = document.getElementById("model").value;

    // fetch last saved settings from flask.
    fetch("http://localhost:5000/preferences")
        .then(response => response.json())
        .then(data => {
            // Do something with the fetched data, e.g., populate the form fields
            document.getElementById("username").value = data.username;
            document.getElementById("assistant_name").value = data.assistant_name;
            document.getElementById("assistant_personality").value = data.assistant_personality;
            document.getElementById("model").value = data.model;
        })
        .catch(error => {
            console.error("Error fetching settings:", error);
        });
    
}