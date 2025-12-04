from settings import settings

GROUP_RIGHTS = settings.GROUP_RIGHTS

def check_rights(group, rights):
    if group in GROUP_RIGHTS:
        for right in rights:
            if not right in GROUP_RIGHTS[group]:
                return False
            return True
    else:
        return False

