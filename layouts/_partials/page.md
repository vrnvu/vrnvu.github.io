# {{ if .IsHome }}{{ site.Title }}{{ else }}{{ .Title }}{{ end }}

{{ if eq .Section "writing" -}}
{{ site.Params.author }}{{ if .IsPage }} · {{ .Date.Format "2006-01-02" }}{{ end }}

{{ end -}}
[Canonical page]({{ .Permalink }})

{{ if eq .Kind "term" -}}
{{ .Description }}

{{ end -}}
{{ .RenderShortcodes | strings.TrimSpace }}
{{ if .IsHome }}
## Writing

{{ range where site.RegularPages.ByDate.Reverse "Section" "writing" -}}
- [{{ .Title }}]({{ .Permalink }})
{{ end }}
## Explore

{{ range site.Menus.main -}}
- [{{ .Name }}]({{ .Page.Permalink }})
{{ end -}}
{{ else if .IsBranch }}
{{ range .Pages -}}
- [{{ .Title }}]({{ .Permalink }})
{{ end -}}
{{ end -}}
