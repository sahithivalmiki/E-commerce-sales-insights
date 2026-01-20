fetch('/api/kpis')
.then(r=>r.json())
.then(d=>{
document.getElementById('sales').innerHTML="Total Sales: "+d.total_sales
document.getElementById('orders').innerHTML="Orders: "+d.total_orders
document.getElementById('aov').innerHTML="AOV: "+d.aov
})


fetch('/api/monthly_sales')
.then(r=>r.json())
.then(data=>{
let m=data.map(x=>x.Months)
let s=data.map(x=>x.price)
new Chart(monthlyChart,{
type:'line',
data:{labels:m,datasets:[{data:s}]}
})
})


fetch('/api/top_products')
.then(r=>r.json())
.then(data=>{
    let p=data.map(x=>x.product)
let v=data.map(x=>x.price)
new Chart(productChart,{
type:'bar',
data:{labels:p,datasets:[{data:v}]}
})
})


function download(){
let s=document.getElementById('start').value
let e=document.getElementById('end').value
window.location=`/api/generate_report?start=${s}&end=${e}`
}