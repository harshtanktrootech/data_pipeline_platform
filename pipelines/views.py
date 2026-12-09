from django.conf import settings
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.core.files.storage import FileSystemStorage
from django.shortcuts import get_object_or_404, redirect, render

from etl.runner import execute_pipeline
from executions.models import PipelineExecution
from pipelines.forms import PipelineForm, RunPipelineForm
from pipelines.models import Pipeline

User = get_user_model()


def pipeline_list(request):
    pipelines = Pipeline.objects.all()
    return render(
        request,
        "pipelines/pipeline_list.html",
        {"pipelines": pipelines},
    )


def pipeline_create(request):
    form = PipelineForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        user = request.user if request.user.is_authenticated else User.objects.first()
        if user is None:
            messages.warning(request, "No user found. Please create a superuser first.")
            return redirect("pipelines:create")

        pipeline = form.save(commit=False)
        pipeline.created_by = user
        pipeline.save()

        messages.success(request, f"Pipeline '{pipeline.name}' created successfully.")
        return redirect("pipelines:list")

    return render(
        request,
        "pipelines/pipeline_create.html",
        {"form": form},
    )


def pipeline_run(request, pipeline_id):
    pipeline = get_object_or_404(Pipeline, id=pipeline_id)

    if not pipeline.is_active:
        messages.warning(request, f"Pipeline '{pipeline.name}' is inactive.")
        return redirect("pipelines:list")

    form = RunPipelineForm(request.POST or None, request.FILES or None)

    if request.method == "POST":
        if form.is_valid():
            uploaded_file = form.cleaned_data["file"]

            # Save uploaded file to media/uploads/
            storage = FileSystemStorage(location=settings.MEDIA_ROOT / "uploads")
            saved_name = storage.save(uploaded_file.name, uploaded_file)
            file_path = storage.path(saved_name)

            # Create execution record
            execution = PipelineExecution.objects.create(
                pipeline=pipeline,
                file_name=uploaded_file.name,
                file_path=file_path,
                status=PipelineExecution.Status.RUNNING,
            )

            # Run ETL
            execute_pipeline(file_path, execution)

            if execution.status == PipelineExecution.Status.FAILED:
                messages.warning(request, f"Execution #{execution.id} failed.")
            else:
                messages.success(request, f"Execution #{execution.id} completed ({execution.status}).")

            return redirect("executions:detail", execution_id=execution.id)

        messages.warning(request, "Please upload a valid .csv file.")

    return render(
        request,
        "pipelines/pipeline_run.html",
        {"pipeline": pipeline, "form": form},
    )