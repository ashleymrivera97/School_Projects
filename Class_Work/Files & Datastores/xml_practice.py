import xml.etree.ElementTree as ET

# Reading an XML File

tree = ET.parse('sample.xml')
movies = tree.getroot()
for movie in movies.findall('movie'):
    year = int(movie.find("year").text)

if (year > 1970):
    title = movie.find('title').text

director = movie.find('director').text

rating = float(movie.find("rating").text)

lang = movie.attrib['language']

print (' | '.join([title.ljust(35),
director.ljust(20),
str(year),
'IMDB: ' + str(rating),
lang.ljust(10)
])

)

# Writing an XML file

tree = ET.parse('sample.xml')

root = tree.getroot()

new_node = ET.SubElement(root, 'movie')

new_node.attrib['id'] = '5'

new_node.attrib['language'] = 'English'

title_node = ET.SubElement(new_node, 'title')

title_node.text = 'The Good, the Bad and the Ugly'

director_node = ET.SubElement(new_node, 'director')

director_node.text = 'Sergio Leone'

year_node = ET.SubElement(new_node, 'year')

year_node.text = '1966'

rating_node = ET.SubElement(new_node, 'rating')

rating_node.text = '8.8'

ET.indent(root, space=' ')

ET.tostring(root, encoding='utf-8')

tree.write('output.xml')