from django.shortcuts import get_object_or_404, render
from executions.models import PipelineExecution


def execution_list(request):
    executions = PipelineExecution.objects.select_related("pipeline").all()

    pipeline_id = request.GET.get("pipeline")
    if pipeline_id:
        executions = executions.filter(pipeline_id=pipeline_id)

    return render(
        request,
        "executions/execution_list.html",
        {"executions": executions},
    )


def execution_detail(request, execution_id):
    execution = get_object_or_404(
        PipelineExecution.objects.select_related("pipeline"),
        id=execution_id,
    )
    errors = execution.errors.all()
    saved_attendance = execution.attendance_records.select_related("employee").all()

    return render(
        request,
        "executions/execution_detail.html",
        {
            "execution": execution,
            "errors": errors,
            "saved_attendance": saved_attendance,
        },
    )