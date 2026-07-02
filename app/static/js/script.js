// ======================================
// CreditLens JavaScript
// ======================================

// Loading Animation

const form = document.getElementById("predictionForm");

if(form){

    form.addEventListener("submit",function(){

        const btn=document.getElementById("predictBtn");

        btn.disabled=true;

        btn.innerHTML=`
        <span class="spinner-border spinner-border-sm"></span>
        Analyzing Applicant...
        `;

    });

}


// Smooth Scroll

document.querySelectorAll('a[href^="#"]').forEach(anchor=>{

anchor.addEventListener('click',function(e){

e.preventDefault();

document.querySelector(this.getAttribute('href')).scrollIntoView({

behavior:'smooth'

});

});

});