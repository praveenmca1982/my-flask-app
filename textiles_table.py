from flask import Flask,render_template,request
import mysql.connector
app=Flask(__name__)
db=mysql.connector.connect(host="localhost",user="root",password="1234",database="museum")
@app.route("/")
def index():
    cursor = db.cursor()
    cursor.execute("SELECT an_id FROM textiles_table")  # assuming 'id' is your PK
    ids = cursor.fetchall()
    cursor.close()

    # Build dropdown HTML in Python
    dp = '<select name="ticket_id">'
    for row in ids:
        dp += f'<option value="{row[0]}">{row[0]}</option>'
    dp += '</select>'

    return render_template("textiles_table.html", dropdown=dp)

@app.route("/save",methods=["POST"])
def save():
    t1=request.form["t1"]
    t2=request.form["t2"]
    t3=request.form["t3"]
    t4=request.form["t4"]
    t5=request.form["t5"]
    t6=request.form["t6"]
    t7=request.form["t7"]
    t8=request.form["t8"]
    t9=request.form["t9"]
    t10=request.form["t10"]
    t11=request.form["t11"]
    
    cursor=db.cursor()
    cursor.execute("INSERT INTO textiles_table VALUES ("+t1+",'"+t2+"','"+t3+"','"+t4+"',"+t5+",'"+t6+"','"+t7+"','"+t8+"','"+t9+"','"+t10+"','"+t11+"')")
    db.commit()
    cursor.close()
    return "save"
@app.route("/delete",methods=["POST"])
def delete():
    t1=request.form["t1"]
    cursor=db.cursor()
    cursor.execute("delete from textiles_table where an_id="+t1+"")
    db.commit()
    cursor.close()
    return "Deleted"
@app.route("/update", methods=["POST"])
def update():
    t1 = request.form["t1"]  
    t2 = request.form["t2"]  
    t3 = request.form["t3"]  
    t4 = request.form["t4"]  
    t5 = request.form["t5"]  
    t6 = request.form["t6"]  
    t7 = request.form["t7"]  
    t8 = request.form["t8"]
    t9 = request.form["t9"] 
    t10 = request.form["t10"]  
    t11 = request.form["t11"] 
    cursor = db.cursor()
    cursor.execute("update textiles_table set textile_name ='"+t2+"', doreg ='"+t3+"',color = '"+t4+"', length= "+t5+", fab_material = '"+t6+"',source = '"+t7+"', bidding= '"+t8+"', condition1= '"+t9+"', rel_period= '"+t10+"', rec_from= '"+t11+"' WHERE an_id = "+t1+"")
    db.commit()
    cursor.close()
    return "Updated"
@app.route("/allsearch",methods=["POST"])
def allsearch():
    cursor=db.cursor()
    cursor.execute("select * from textiles_table")
    data=cursor.fetchall()
    cursor.close()
    return render_template('textiles_table_search.html',data=data)
@app.route("/psearch",methods=["POST"])
def psearch():
    t1=request.form["t1"]
    cursor=db.cursor()
    cursor.execute("select * from textiles_table where an_id="+t1+"")
    data=cursor.fetchall()
    cursor.close()
    return render_template('textiles_table_search.html',data=data)

@app.route("/spsearchformopen",methods=["POST"])
def spsearchformopen():
    return render_template('spsearch.html')
@app.route("/spsearch",methods=["POST"])
def spsearch():
    t1=request.form["t1"]
    col=request.form["col"]
    cursor=db.cursor()
    cursor.execute("select * from textiles_table where "+col+"= '"+t1+"'")
    data=cursor.fetchall()
    cursor.close()
    return render_template('textiles_table_search.html',data=data)

if __name__=="__main__":
    app.run(debug=True,port=5590)