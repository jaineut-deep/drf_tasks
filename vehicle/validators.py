import re
from rest_framework.serializers import ValidationError


class TitleValidator:

    def __init__(self, field):
        self.field = field

    def __call__(self, value):
        regular = re.compile(r'^[A-Za-z0-9.\- ]+$')
        tmp_val = dict(value).get(self.field)
        if not bool(regular.match(tmp_val)):
            raise ValidationError("Title is not ok")
