const btn = document.querySelector("#btn");

btn.addEventListener("click", (event)=> {
    
    let taskcb = [];
    for(let k of document.querySelectorAll("input[class=task]:checked")){
        taskcb.push(k.id);
        };

    let listAV = {
    
        "pseudo" : (document.querySelectorAll("input[type=text]")[0].value),

        "password" : (document.querySelectorAll("input[type=password]")[0].value),

        "animachat" : (document.querySelector("input[id='animachat']").value),

        "numachatM" : Number((document.querySelectorAll("input[type=number]")[0].value)),
        "numachatF" : Number((document.querySelectorAll("input[type=number]")[1].value)),

        "navig"  : (document.querySelector("select").value),
    };
    

    // envoi de la liste cbs à Flask :

    fetch("/lancerAV", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(listAV)
    })

    // récup infos de flask dans console:
    .then(response => response.json())
    .then(data => {
        console.log(data.message);
    })
    .catch(error => {
        console.error("Erreur :", error);
    });


})