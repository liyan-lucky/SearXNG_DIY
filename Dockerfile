FROM searxng/searxng:latest@sha256:d33fb80abb0cfc1fcb131d2d6eb85f9de0db11c6b0c37b173f2131611cc5566e

COPY settings.yml /etc/searxng/settings.yml
COPY engines/comic_sites.py /usr/local/searxng/searx/engines/comic_sites.py
