default: sync

sync:
    rsync -av --exclude '__pycache__' code/ me@xen:prj/fundy/
