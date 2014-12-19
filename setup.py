# -*- coding: utf-8 -*-
from setuptools import setup, find_packages


setup(name='Products.Utf8Splitter',
      version='3.0',
      description='utf-8 splitter / normalizer for Zope ZCTextIndex',
      url='http://plinn.org',
      author="Benoît Pin – MINES ParisTech – Armines",
      author_email="benoit.pin@mines-paristech.fr",
      license="GPL",
      packages=find_packages(),
      include_package_data=True,
      namespace_packages=['Products'],
      zip_safe=False,
      install_requires=[] #TODO
      )
