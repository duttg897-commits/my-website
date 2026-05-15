from flask import Flask, render_template, send_from_directory, Response

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return render_template('index.html')


# Google Verification File
@app.route('/google8dc1ec71a0e9b291.html')
def google_verify():
    return send_from_directory('.', 'google8dc1ec71a0e9b291.html')


# Sitemap
@app.route('/sitemap.xml')
def sitemap():
    sitemap_xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
   <url>
      <loc>https://my-portfolio-so82.onrender.com/</loc>
   </url>
</urlset>"""

    return Response(sitemap_xml, mimetype='application/xml')


if __name__ == '__main__':
    app.run(debug=True)