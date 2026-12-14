from flask import Flask,render_template,request
import mysql.connector
app=Flask(__name__)
db=mysql.connector.connect(host="localhost",user="root",password="1234",database="museum")
@app.route("/")
def index():
    cursor = db.cursor()
    cursor.execute("SELECT mu_libmem_id FROM library_membership")  # assuming 'id' is your PK
    ids = cursor.fetchall()
    cursor.close()

    # Build dropdown HTML in Python
    dp = '<select name="ticket_id">'
    for row in ids:
        dp += f'<option value="{row[0]}">{row[0]}</option>'
    dp += '</select>'

    return render_template("library_membership.html", dropdown=dp)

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
    
    cursor=db.cursor()
    cursor.execute("INSERT INTO library_membership VALUES ("+t1+",'"+t2+"','"+t3+"',"+t4+",'"+t5+"',"+t6+","+t7+",'"+t8+"','"+t9+"')")
    db.commit()
    cursor.close()
    return "save"

@app.route("/delete",methods=["POST"])
def delete():
    t1=request.form["t1"]
    cursor=db.cursor()
    cursor.execute("delete from library_membership where mu_libmem_id="+t1+"")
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
    cursor = db.cursor()
    cursor.execute("update library_membership set mem_name ='"+t2+"', address ='"+t3+"',age = "+t4+", sex= '"+t5+"', phone_no = "+t6+", amt_of_mem_card = "+t7+", validity= '"+t8+"', membership_for= '"+t9+"' WHERE mu_libmem_id = "+t1+"")
    db.commit()
    cursor.close()
    return "Updated"

@app.route("/allsearch",methods=["POST"])
def allsearch():
    cursor=db.cursor()
    cursor.execute("select * from library_membership")
    data=cursor.fetchall()
    cursor.close()
    return render_template('library_membership_search.html',data=data)

@app.route("/psearch",methods=["POST"])
def psearch():
    t1=request.form["t1"]
    cursor=db.cursor()
    cursor.execute("select * from library_membership where mu_libmem_id="+t1+"")
    data=cursor.fetchall()
    cursor.close()
    return render_template('library_membership_search.html',data=data)

@app.route("/spsearchformopen",methods=["POST"])
def spsearchformopen():
    return render_template('spsearch.html')
@app.route("/spsearch",methods=["POST"])
def spsearch():
    t1=request.form["t1"]
    col=request.form["col"]
    cursor=db.cursor()
    cursor.execute("select * from library_membership where "+col+"= '"+t1+"'")
    data=cursor.fetchall()
    cursor.close()
    return render_template('library_membership_search.html',data=data)
if __name__=="__main__":
    app.run(debug=True,port=5555)