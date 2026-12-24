// Shows one language at a time. Without this script, the page has both, one after the other, and the tabs are links to them
const tabs = [...document.querySelectorAll('.tabs a')]
const panels = tabs.map(tab => document.querySelector(tab.hash))

function show(index) {
  tabs.forEach((tab, i) => {
    tab.setAttribute('aria-selected', i === index)
    tab.tabIndex = i === index ? 0 : -1
    panels[i].hidden = i !== index
  })
}

// A link may lead to a place in the language that is hidden, such as #blood-install
function follow() {
  const place = location.hash.length > 1 && document.getElementById(location.hash.slice(1))
  const index = panels.findIndex(panel => place && panel.contains(place))
  if (index < 0) return
  show(index)
  place.scrollIntoView()
}

document.querySelector('.tabs').setAttribute('role', 'tablist')
tabs.forEach((tab, i) => {
  tab.setAttribute('role', 'tab')
  tab.setAttribute('aria-controls', panels[i].id)
  panels[i].setAttribute('role', 'tabpanel')
  panels[i].setAttribute('aria-labelledby', tab.id)
  tab.addEventListener('click', event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey) return
    event.preventDefault()
    show(i)
    history.replaceState(null, '', tab.hash)
  })
  tab.addEventListener('keydown', event => {
    const next = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: tabs.length - 1 }[event.key]
    if (next === undefined) return
    event.preventDefault()
    const other = tabs[(next + tabs.length) % tabs.length]
    other.focus()
    other.click()
  })
})
show(0)
follow()
addEventListener('hashchange', follow)
