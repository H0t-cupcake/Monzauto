const btn = document.querySelector("#btn");

btn.addEventListener("click", (event)=> {

    let noeuf = [];
    for(let j of document.querySelectorAll("input[class=noeuf]")){
        noeuf.push(j.value);
        };
    
    let taskcb = [];
    for(let k of document.querySelectorAll("input[class=task]:checked")){
        taskcb.push(k.id);
        };

    let cbs = {
    
        "pseudo" : (document.querySelectorAll("input[type=text]")[0].value),

        "password" : (document.querySelectorAll("input[type=password]")[0].value),

        "sante" : Number(document.querySelector("input[type=range]").value),

        "noeuf1" : Number(noeuf[0]),
        "noeuf2" : Number(noeuf[1]),
        "noeuf3" : Number(noeuf[2]),
        "noeuf4" : Number(noeuf[3]),

        "tasklist" : taskcb,

        "navig"  : (document.querySelector("select").value),
    };
    

    // envoi de la liste cbs à Flask :

    fetch("/lancer", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(cbs)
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