/* @ds-bundle: {"format":4,"namespace":"DungDS","components":[{"name":"Button"}]} */
(function () {
  var h = window.React.createElement;
  function Arrow() {
    return h('svg', { className: 'dds-btn__icon', viewBox: '0 0 12 12', 'aria-hidden': 'true' },
      h('path', { d: 'M2 6h8M6.5 2.5 10 6l-3.5 3.5', fill: 'none', stroke: 'currentColor', strokeWidth: 1.8, strokeLinecap: 'round', strokeLinejoin: 'round' }));
  }
  function Loader() {
    return h('span', { className: 'dds-btn__loader', 'aria-hidden': 'true' });
  }
  function Button(props) {
    var variant = props.variant || 'filled';
    var size = props.size || 'large';
    var radius = props.radius || 'pill';
    var icon = props.icon === undefined ? 'right' : props.icon;
    var chip = !props.loading && icon !== 'none' && variant !== 'text';
    var cls = ['dds-btn', 'dds-btn--' + variant, 'dds-btn--' + size, 'dds-btn--r' + radius];
    if (chip) cls.push('dds-btn--chip-' + icon);
    if (props.state) cls.push('is-' + props.state);
    if (props.loading) cls.push('is-loading');
    if (props.className) cls.push(props.className);
    var chipEl = h('span', { className: 'dds-btn__chip' }, Arrow());
    var label = h('span', { className: 'dds-btn__label' }, props.children);
    var inner = props.loading ? Loader() :
      h('span', { className: 'dds-btn__inner' }, chip && icon === 'left' ? chipEl : null, label, chip && icon === 'right' ? chipEl : null, variant === 'text' && icon !== 'none' ? Arrow() : null);
    return h('button', {
      type: props.type || 'button', className: cls.join(' '), onClick: props.onClick,
      disabled: props.disabled || props.state === 'disabled', 'aria-busy': props.loading ? 'true' : undefined,
      'aria-label': props.loading ? (props['aria-label'] || 'Loading') : props['aria-label']
    }, inner);
  }
  window.DungDS = { Button: Button };
})();
