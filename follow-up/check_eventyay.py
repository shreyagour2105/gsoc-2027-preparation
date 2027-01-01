"""Run selected Eventyay functions against Django/SQLite, not the full application."""
import ast
from decimal import Decimal
from functools import partial, reduce
from pathlib import Path
from types import SimpleNamespace

import django
from django.conf import settings

settings.configure(INSTALLED_APPS=[],DATABASES={"default":{"ENGINE":"django.db.backends.sqlite3","NAME":":memory:"}},SECRET_KEY='isolated-tests')
django.setup()
from django.db import connection, models
from django.db.models import BooleanField, Count, ExpressionWrapper, F, Func, IntegerField, OuterRef, Q, Subquery, Value
from django.db.models.functions import Coalesce
from django.core.files import File

class Position(models.Model):
    class Meta:
        app_label = 'local'

class Answer(models.Model):
    position = models.ForeignKey(Position, related_name='answers',on_delete=models.CASCADE)
    question = models.IntegerField()
    answer = models.TextField()
    class Meta:
        app_label = 'local'

class Checkin(models.Model):
    TYPE_ENTRY = 'entry'
    position = models.ForeignKey(Position,related_name='checkins',on_delete=models.CASCADE)
    type = models.CharField(max_length=6,default=TYPE_ENTRY)
    list_id = models.IntegerField()
    class Meta:
        app_label = 'local'

class QuestionOption:
    pass

def load(path, *names):
    tree=ast.parse(Path(path).read_text())
    nodes=[n for n in tree.body if getattr(n,'name',None) in names]
    assert len(nodes)==len(names)
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),'exec'),globals())

def run_service(path):
    names=('_is_empty_answer','_save_answers') if '_is_empty_answer' in Path(path).read_text() else ('_save_answers',)
    load(path,*names)
    cases=[('',None),(None,None),([],None),(Decimal('0'),'0'),(False,'False'),('updated','updated')]
    failures=[]
    for old in (False,True):
        for value,expected in cases:
            op=Position.objects.create()
            if old:
                op.answers.create(question=1,answer='before')
            op=Position.objects.prefetch_related('answers').get(pk=op.pk)
            saved={row.question:row for row in op.answers.all()}
            _save_answers(op,saved,{1:value})
            expected_rows=[] if expected is None else [expected]
            actual=[row.answer for row in op.answers.all()]
            fresh=list(Answer.objects.filter(position=op).values_list('answer',flat=True))
            if actual!=expected_rows or fresh!=expected_rows:
                failures.append((old,repr(value),actual,fresh))
    return failures

def query_results(path,legacy):
    load(path,'Equal','GreaterEqualThan','GreaterThan','LowerEqualThan','LowerThan','InList','tolerance')
    if legacy:
        LowerEqualThan.arg_joiner=' < '
    load('ey8/app/eventyay/base/services/checkin.py','SQLLogic')
    ids=[]
    for count in (0,1,2):
        op=Position.objects.create()
        ids.append(op.pk)
        for _ in range(count):
            op.checkins.create(list_id=1)
        op.checkins.create(list_id=2)
        op.checkins.create(type='exit',list_id=1)
    logic=SQLLogic(SimpleNamespace(pk=1))
    result=[]
    for operator in ('<=','<'):
        q=logic.apply({operator:[{'var':'entries_number'},1]})
        result.append([Position.objects.filter(pk=pk).filter(q).exists() for pk in ids])
    return result

with connection.schema_editor() as editor:
    for model in (Position,Answer,Checkin):
        editor.create_model(model)
print('Django',django.get_version(),'SQLite; isolated functions only')
old=run_service('ey/app/eventyay/base/services/checkin.py')
new=run_service('work/ey/app/eventyay/base/services/checkin.py')
print('Answer checks, original:',12-len(old),'/12; failures:',old)
print('Answer checks, revised:',12-len(new),'/12; failures:',new)
assert len(old)==4 and not new
path='ey8/app/eventyay/helpers/jsonlogic_query.py'
old_sql=query_results(path,True)
new_sql=query_results(path,False)
print('Counts 0/1/2, ordered <= then <, old:',old_sql,'new:',new_sql)
assert old_sql==[[True,False,False],[True,False,False]]
assert new_sql==[[True,True,False],[True,False,False]]
