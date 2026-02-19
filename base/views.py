from django.http import HttpResponse
from .models import Record

def home_view(request):
    message = ""
    
    if request.method == "GET" and 'record_text' in request.GET:
        text_value = request.GET.get('record_text')
        if text_value.strip():  # Make sure it's not empty
            Record.objects.create(text=text_value)
            message = f"<p class='success'>Successfully added: <strong>{text_value}</strong></p>"

    html = f"""
    <html>
    <head>
        <title>Home - Add Record</title>
        <style>
            body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f4f4f9; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }}
            .container {{ background: white; padding: 30px; border-radius: 8px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); text-align: center; width: 100%; max-width: 400px; }}
            input[type="text"] {{ width: 90%; padding: 10px; margin: 15px 0; border: 1px solid #ccc; border-radius: 4px; font-size: 16px; }}
            button {{ background-color: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 4px; cursor: pointer; font-size: 16px; width: 100%; }}
            button:hover {{ background-color: #0056b3; }}
            .success {{ color: #28a745; margin-top: 15px; font-weight: bold; background: #e8f5e9; padding: 10px; border-radius: 4px; }}
            .links {{ margin-top: 25px; }}
            a {{ color: #007bff; text-decoration: none; font-weight: 500; }}
            a:hover {{ text-decoration: underline; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h2>Add a New Record</h2>
            <form method="GET" action="/add/">
                <input type="text" name="record_text" placeholder="Type something to save..." required>
                <button type="submit">Save to Database</button>
            </form>
            {message}
            <div class="links">
                <a href="/show">View All Stored Records &rarr;</a>
            </div>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)

def show_records(request):
    records = Record.objects.all()
    
    list_items = ""
    for r in records:
        list_items += f"<li><span class='id-badge'>ID {r.id}</span> {r.text}</li>"
        
    if not records:
        list_items = "<p style='text-align:center; color:#666;'>No records found yet. Go back and add some!</p>"

    html = f"""
    <html>
    <head>
        <title>Database Records</title>
        <style>
            body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f4f4f9; display: flex; justify-content: center; padding-top: 50px; margin: 0; }}
            .container {{ background: white; padding: 30px; border-radius: 8px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); width: 100%; max-width: 500px; }}
            h2 {{ text-align: center; color: #333; margin-top: 0; }}
            ul {{ list-style-type: none; padding: 0; }}
            li {{ background: #f8f9fa; margin: 10px 0; padding: 15px; border-left: 5px solid #007bff; border-radius: 4px; display: flex; align-items: center; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }}
            .id-badge {{ background: #007bff; color: white; padding: 4px 8px; border-radius: 4px; font-size: 0.85em; margin-right: 15px; font-weight: bold; }}
            .links {{ text-align: center; margin-top: 30px; }}
            a {{ color: #007bff; text-decoration: none; font-weight: bold; background: #f4f4f9; padding: 10px 20px; border-radius: 4px; transition: background 0.3s; }}
            a:hover {{ background: #e2e2ea; text-decoration: none; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h2>Stored Records</h2>
            <ul>
                {list_items}
            </ul>
            <div class="links">
                <a href="/add">&larr; Back to Homepage</a>
            </div>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)