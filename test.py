from flask import Flask, request
import mysql.connector
app = Flask(__name__)
db = mysql.connector.connect(host="localhost", user="root", password="1234", database="museum")
@app.route("/")
def index():
    cursor = db.cursor()
    cursor.execute("SELECT s_no FROM basic_tkt_table")
    ids = cursor.fetchall()
    cursor.close()
    # Build dropdown in Python
    dropdown_html = '<select name="ticket_id">'
    for row in ids:
        dropdown_html += f'<option value="{row[0]}">{row[0]}</option>'
    dropdown_html += '</select>'
    # Return full HTML directly
    return f"""
    <html>
    <head><title>Ticket Form</title></head>
    <body>
        <form method="POST" action="/save">
            <table border="1" cellpadding="5" cellspacing="0">
                <tr>
                    <td>Select Ticket ID</td>
                    <td>{dropdown_html}</td>
                </tr>
              
    </body>
    </html>
    """
if __name__=="__main__":
    app.run(debug=True,port=9090)