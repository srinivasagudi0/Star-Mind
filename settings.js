function getSettings() {

    // fetch last saved settings from flask.
    fetch("http://127.0.0.1:5001/preferences")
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

document.addEventListener("DOMContentLoaded", getSettings);

function saveSettings(event) {
    event.preventDefault(); // Prevent the default form submission

    // Get the values from the form fields
    const username = document.getElementById("username").value;
    const assistant_name = document.getElementById("assistant_name").value;
    const assistant_personality = document.getElementById("assistant_personality").value;
    const model = document.getElementById("model").value;

    // Create an object to send to the backend
    const settingsData = {
        username: username,
        assistant_name: assistant_name,
        assistant_personality: assistant_personality,
        model: model
    };
    
    // Send the data to the backend using fetch
    fetch("http://127.0.0.1:5001/preferences/update", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(settingsData)
    })
    .then(response => response.json())
    .then(data => {
        console.log("Settings saved:", data);
    })
    .catch(error => {
        console.error("Error saving settings:", error);
    }); 
}
