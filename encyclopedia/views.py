from django.shortcuts import render, redirect
import markdown2

from . import util
from .forms import SearchForm, NewEntryForm, EditEntryForm




def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries(),
        "search_form": SearchForm()
    })

def entry(request, title):
    entry = util.get_entry(title)
    if entry is None:
        return render(request, "encyclopedia/error.html", {
            "message": "The requested page was not found.",
            "search_form": SearchForm()
        })
    else:
        # Convertir Markdown a HTML
        html_content = markdown2.markdown(entry)
        
        return render(request, "encyclopedia/entry.html", {
            "title": title,
            "content": html_content,
            "search_form": SearchForm()
        })
        
def new_entry(request):
    if request.method == "POST":
        form = NewEntryForm(request.POST)
        if form.is_valid():
            action = request.POST.get("action", "save")
            title = form.cleaned_data["title"].strip()
            content = form.cleaned_data["content"].strip()
            original_markdown = request.POST.get("original_markdown", "").strip()

            if action == "preview":
                preview_html = markdown2.markdown(content)
                return render(request, "encyclopedia/new_entry.html", {
                    "form": form,
                    "preview_mode": True,
                    "preview_html": preview_html,
                    "original_markdown": content,
                    "search_form": SearchForm()
                })

            if action == "edit_markdown":
                restored_form = NewEntryForm(initial={
                    "title": title,
                    "content": original_markdown or content
                })
                return render(request, "encyclopedia/new_entry.html", {
                    "form": restored_form,
                    "search_form": SearchForm()
                })

            if original_markdown:
                content = original_markdown

            # Verificar si ya existe una entrada con ese título
            if util.get_entry(title) is not None:
                return render(request, "encyclopedia/new_entry.html", {
                    "form": form,
                    "error": "An entry with this title already exists.",
                    "search_form": SearchForm()
                })
            
            # Guardar la entrada
            util.save_entry(title, content)
            return redirect("entry", title=title)
    else:
        form = NewEntryForm()
    
    return render(request, "encyclopedia/new_entry.html", {
        "form": form,
        "search_form": SearchForm()
    })        
        
def search(request):
    if request.method == "POST":
        form = SearchForm(request.POST)
        if form.is_valid():
            query = form.cleaned_data["q"].strip()
            
            # Si la query está vacía, redirigir al índice
            if not query:
                return redirect("index")
            
            entries = util.list_entries()
            
            # Buscar coincidencia exacta (case-insensitive)
            exact_match = None
            for entry in entries:
                if entry.lower() == query.lower():
                    exact_match = entry
                    break
            
            # Si hay coincidencia exacta, redirigir a esa página
            if exact_match:
                return redirect("entry", title=exact_match)
            
            # Si no hay coincidencia exacta, mostrar resultados que contengan la query
            matching_entries = [entry for entry in entries if query.lower() in entry.lower()]
            
            return render(request, "encyclopedia/search_results.html", {
                "query": query,
                "matching_entries": matching_entries,
                "search_form": SearchForm()
            })
    
    return redirect("index")


def edit_entry(request, title):
    entry_content = util.get_entry(title)
    
    if entry_content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "The requested page was not found.",
            "search_form": SearchForm()
        })
    
    if request.method == "POST":
        form = EditEntryForm(request.POST)
        if form.is_valid():
            action = request.POST.get("action", "save")
            content = form.cleaned_data["content"].strip()
            original_markdown = request.POST.get("original_markdown", "").strip()

            if action == "preview":
                preview_html = markdown2.markdown(content)
                return render(request, "encyclopedia/edit_entry.html", {
                    "title": title,
                    "form": form,
                    "preview_mode": True,
                    "preview_html": preview_html,
                    "original_markdown": content,
                    "search_form": SearchForm()
                })

            if action == "edit_markdown":
                restored_form = EditEntryForm(initial={
                    "content": original_markdown or content
                })
                return render(request, "encyclopedia/edit_entry.html", {
                    "title": title,
                    "form": restored_form,
                    "search_form": SearchForm()
                })

            if original_markdown:
                content = original_markdown

            util.save_entry(title, content)
            return redirect("entry", title=title)
    else:
        form = EditEntryForm(initial={"content": entry_content})
    
    return render(request, "encyclopedia/edit_entry.html", {
        "title": title,
        "form": form,
        "search_form": SearchForm()
    })
    
    
def random_page(request):
    import random
    entries = util.list_entries()
    if entries:
        random_entry = random.choice(entries)
        return redirect("entry", title=random_entry)
    else:
        return render(request, "encyclopedia/error.html", {
            "message": "No entries available.",
            "search_form": SearchForm()
        })    