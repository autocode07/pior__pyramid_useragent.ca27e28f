import re
import collections

from user_agents.parsers import UserAgent as UserAgentClassifier

"""
Parse the User-Agent header of a Pyramid request. The parsed User-Agent is
available on request.user_agent_parsed.

The parsing operation is safe: mal-formed User-Agent components are ignored.
"""

def includeme(config):
    """
    Set up a request method ``user_agent_parsed`` returning an instance of
    :py:class:`UserAgent` initialized with the client User-Agent.
    """

    config.add_request_method(get_user_agent_parsed,
                              'user_agent_parsed',
                              reify=True) #pragma NOCOVER
    config.add_request_method(get_user_agent_classified,
                              'user_agent_classified',
                              reify=True) #pragma NOCOVER

def get_user_agent_parsed(request):
    return UserAgent(request.user_agent)

def get_user_agent_classified(request):
    return UserAgentClassifier(request.user_agent or '')


class UserAgentComponent(object):
    """
    Simple object representing a single User-Agent component
    """

    def __init__(self, name=None, version=None, comments=None):
        self.name = name
        """Name part of a User-Agent component"""

        self.version = version
        """Version part of a User-Agent component"""

        self.comments = comments
        """Comment part of a User-Agent component as a list"""

    def __str__(self):
        if self.version is None:
            return '%s' % (self.name)
        else:
            return '%s/%s' % (self.name, self.version)

    def __repr__(self):
        return '<UserAgentComponent %s/%s>' % (self.name, self.version)


import re

class UserAgentComponent(object):
    """Represents a single component of a User-Agent string"""
    
    def __init__(self, name, version=None, comment=None):
        self.name = name
        self.version = version
        self.comment = comment
    
    def __str__(self):
        result = self.name
        if self.version:
            result += '/' + self.version
        if self.comment:
            result += ' (' + self.comment + ')'
        return result
    
    def __repr__(self):
        return f"UserAgentComponent(name='{self.name}', version='{self.version}', comment='{self.comment}')"

class UserAgent(object):
    """
    Extract User-Agent components from a string.

    .. NOTE:: The parsing operation is safe: mal-formed User-Agent components
       are ignored.
    """
    UAREGEX = re.compile('([^/ ]+)(/(\\S+))?( \\(([^\\)]*)\\))?')

    def __init__(self, string=None):
        """TODO: Implement this function"""
        self.components = []
        if string:
            self.parse(string)

    @property
    def maincomponent(self):
        """Most significant :py:class:`UserAgentComponent`"""
        """TODO: Implement this function"""
        return self.components[0] if self.components else None

    def parse(self, string):
        """Parse a User-Agent string"""
        """TODO: Implement this function"""
        self.components = []
        if not string:
            return
        
        matches = self.UAREGEX.findall(string)
        for match in matches:
            name = match[0]
            version = match[2] if match[2] else None
            comment = match[4] if match[4] else None
            
            component = UserAgentComponent(name, version, comment)
            self.components.append(component)

    def __repr__(self):
        """TODO: Implement this function"""
        return f"UserAgent(components={self.components})"

    def __str__(self):
        """TODO: Implement this function"""
        return ' '.join(str(component) for component in self.components)
