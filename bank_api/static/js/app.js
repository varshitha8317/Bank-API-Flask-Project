async function createCustomer(){

await fetch("/customers",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({
name:document.getElementById("name").value,
email:document.getElementById("email").value,
phone:document.getElementById("phone").value
})
})

alert("Customer Created")

}



async function createAccount(){

await fetch("/accounts",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({
customer_id:document.getElementById("customer_id").value,
account_type:document.getElementById("account_type").value
})
})

alert("Account Created")

}



async function deposit(){

await fetch("/deposit",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({
account_no:document.getElementById("dep_account").value,
amount:document.getElementById("dep_amount").value
})
})

alert("Deposit Successful")

}



async function withdraw(){

await fetch("/withdraw",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({
account_no:document.getElementById("with_account").value,
amount:document.getElementById("with_amount").value
})
})

alert("Withdraw Successful")

}



async function loadCustomers(){

const response = await fetch("/customers")
const data = await response.json()

const table = document.getElementById("customersTable")

table.innerHTML = `
<tr>
<th>ID</th>
<th>Name</th>
<th>Email</th>
<th>Phone</th>
</tr>
`

data.forEach(c => {

let row = table.insertRow()

row.insertCell(0).innerText = c.id
row.insertCell(1).innerText = c.name
row.insertCell(2).innerText = c.email
row.insertCell(3).innerText = c.phone

})

}



async function loadAccounts(){

const response = await fetch("/accounts")
const data = await response.json()

const table = document.getElementById("accountsTable")

table.innerHTML = `
<tr>
<th>Account</th>
<th>Customer</th>
<th>Type</th>
<th>Balance</th>
</tr>
`

data.forEach(a => {

let row = table.insertRow()

row.insertCell(0).innerText = a.account_no
row.insertCell(1).innerText = a.customer_id
row.insertCell(2).innerText = a.account_type
row.insertCell(3).innerText = a.balance

})

}



async function loadTransactions(){

const response = await fetch("/transactions")
const data = await response.json()

const table = document.getElementById("transactionsTable")

table.innerHTML = `
<tr>
<th>ID</th>
<th>Account</th>
<th>Type</th>
<th>Amount</th>
<th>Time</th>
</tr>
`

data.forEach(t => {

let row = table.insertRow()

row.insertCell(0).innerText = t.id
row.insertCell(1).innerText = t.account_no
row.insertCell(2).innerText = t.transaction_type
row.insertCell(3).innerText = t.amount
row.insertCell(4).innerText = t.timestamp

})

}