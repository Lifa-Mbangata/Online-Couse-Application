
from django.contrib import admin
from .models import Course, Lesson, Question, Choice, Submission, Enrollment


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    fields = ['question_text', 'grade', 'is_exam', 'order']


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 1
    fields = ['choice_text', 'is_correct', 'order']


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1
    fields = ['name', 'order']


class QuestionAdmin(admin.ModelAdmin):
    list_display = ['question_text', 'course', 'grade', 'is_exam', 'order']
    list_filter = ['is_exam', 'course']
    search_fields = ['question_text']
    inlines = [ChoiceInline]


class LessonAdmin(admin.ModelAdmin):
    list_display = ['name', 'course', 'order']
    list_filter = ['course']
    search_fields = ['name']
    inlines = [QuestionInline]


class CourseAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']
    inlines = [LessonInline]


class SubmissionAdmin(admin.ModelAdmin):
    list_display = ['id', 'enrollment', 'submitted_at']
    readonly_fields = ['enrollment', 'submitted_at']


admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
admin.site.register(Submission, SubmissionAdmin)
admin.site.register(Enrollment)
