from setuptools import setup

setup(name='shoppinglistapp',
      version='1.0.0',
      description='Addition and Subtraction Practice App',
      url='https://whatever.org/',
      author='Ashley Rivera',
      author_email='ashmrivera97@gmail.com',
      packages=['shoppinglistapp', 'shoppinglistapp.core'],
      include_package_data=True,
      zip_safe=False)