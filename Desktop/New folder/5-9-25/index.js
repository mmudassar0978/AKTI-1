let new1 = document.getElementById("new1");

let userpass = document.createElement("input");
let label1 = document.createElement("label");
label1.innerHTML = "Password : ";
new1.append(label1);

userpass.type = "password";
userpass.placeholder = "Enter your password";
userpass.required = true;
new1.append(userpass)