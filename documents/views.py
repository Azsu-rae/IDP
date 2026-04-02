import json

from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import ProcessedDocument
from .pipeline import process_document


def upload_view(request):
    return render(request, 'documents/upload.html')


@require_POST
def process_view(request):
    file = request.FILES.get('document')
    if not file:
        messages.error(request, 'Please select a file before submitting.')
        return redirect('upload')

    try:
        result = process_document(file)
        result_dict = result.model_dump()

        file.seek(0)
        doc = ProcessedDocument.objects.create(
            file=file,
            document_type=result.document_type,
            result=result_dict,
            authenticity_verdict=result.authenticity.verdict,
            confidence_score=result.authenticity.confidence,
        )
        return redirect('result', pk=doc.pk)

    except Exception as e:
        messages.error(request, f'Processing failed: {e}')
        return redirect('upload')


def result_view(request, pk):
    doc = get_object_or_404(ProcessedDocument, pk=pk)
    confidence_pct = round(doc.confidence_score * 100)
    return render(request, 'documents/result.html', {
        'doc': doc,
        'confidence_pct': confidence_pct,
    })


def history_view(request):
    docs = ProcessedDocument.objects.all()
    docs_with_pct = [
        {'doc': d, 'confidence_pct': round(d.confidence_score * 100)}
        for d in docs
    ]
    return render(request, 'documents/history.html', {'docs': docs_with_pct})


def download_result_view(request, pk):
    doc = get_object_or_404(ProcessedDocument, pk=pk)
    payload = json.dumps(doc.result, indent=2, ensure_ascii=False)
    response = HttpResponse(payload, content_type='application/json')
    response['Content-Disposition'] = f'attachment; filename="result_{pk}.json"'
    return response
