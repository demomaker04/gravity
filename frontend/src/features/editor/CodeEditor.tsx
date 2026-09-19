interface Props {
  value: string
  onChange: (value: string) => void
}

export default function CodeEditor({ value, onChange }: Props) {
  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Tab') {
      e.preventDefault()
      const el = e.currentTarget
      const start = el.selectionStart
      const end = el.selectionEnd
      const newValue = value.substring(0, start) + '    ' + value.substring(end)
      onChange(newValue)
      requestAnimationFrame(() => {
        el.selectionStart = el.selectionEnd = start + 4
      })
    }
  }

  return (
    <textarea
      value={value}
      onChange={e => onChange(e.target.value)}
      onKeyDown={handleKeyDown}
      spellCheck={false}
      style={{
        flex: 1,
        fontFamily: '"Fira Code", "Cascadia Code", Consolas, monospace',
        fontSize: '0.875rem',
        lineHeight: 1.6,
        padding: '1rem',
        background: '#1e1e1e',
        color: '#d4d4d4',
        border: '1px solid #333',
        borderRadius: 8,
        resize: 'none',
        outline: 'none',
        minHeight: 320,
        width: '100%',
        boxSizing: 'border-box',
      }}
    />
  )
}
