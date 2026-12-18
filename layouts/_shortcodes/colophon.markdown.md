{{ range partial "cxfacts.html" .Page }}
## {{ index . 0 }}

{{ range index . 1 }}- {{ index . 0 }}: {{ index . 1 }}
{{ end }}{{ end }}
