async function predictCarbon() {

    const resultBox = document.getElementById("result");
    const tipsBox = document.getElementById("tips");

    resultBox.innerHTML = "Analyzing...";
    tipsBox.innerHTML = "";

    let data = {
        weight: document.getElementById("weight").value,
        gender: document.getElementById("gender").value,
        diet: document.getElementById("diet").value,
        distance: document.getElementById("distance").value,
        transport: document.getElementById("transport").value
    };

    console.log("Sending data:", data);   

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        console.log("Response received: ", response); 

        if (!response.ok) {
            throw new Error("Server error");
        }

        const result = await response.json();
        console.log("Result:", result); 

        resultBox.innerHTML =
            "🌍 " + result.level + " Carbon Emission: " + result.carbon + " kg CO₂";

        tipsBox.innerHTML = result.tip;

    } catch (error) {
        console.error("ERROR:", error);  
        resultBox.innerHTML = "❌ Error: Cannot connect or server failed!";
    }
}