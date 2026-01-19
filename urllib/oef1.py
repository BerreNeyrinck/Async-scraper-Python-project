from urllib.parse import urlparse

urlparse("scheme://netloc/path;parameters?query#fragment")
# ParseResult(scheme='scheme', netloc='netloc', path='/path;parameters', params='',
#             query='query', fragment='fragment')

o = urlparse("http://docs.python.org:80/3/library/urllib.parse.html?"

             "highlight=params#url-parsing")

# o
# ParseResult(scheme='http', netloc='docs.python.org:80',
#             path='/3/library/urllib.parse.html', params='',
#             query='highlight=params', fragment='url-parsing')

o.scheme
# 'http'

o.netloc
# 'docs.python.org:80'

o.hostname
# 'docs.python.org'

o.port
80

print(o._replace(fragment="").geturl())
# 'http://docs.python.org:80/3/library/urllib.parse.html?highlight=params'