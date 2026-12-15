export interface ButtonProps {
  /** Filled (green pill, charcoal chip), Outlined (white pill, green chip; Figma name kept), Ghost (cream pill), Text (underlined link). Default "filled". */
  variant?: 'filled' | 'outlined' | 'ghost' | 'text';
  /** Heights 56 / 48 / 40 / 32 including the 4px base. Default "large". */
  size?: 'large' | 'medium' | 'small' | 'tiny';
  /** "pill" (default) or a px value from the Figma set, mapped to radius-sm/md/lg. */
  radius?: 'pill' | 4 | 8 | 16 | 32;
  /** Where the round arrow chip sits. Default "right". */
  icon?: 'right' | 'left' | 'none';
  /** Force a visual state for documentation; real hover/pressed come from CSS. */
  state?: 'hover' | 'pressed' | 'disabled';
  /** Replaces the label with a small spinning ring. */
  loading?: boolean;
  disabled?: boolean;
  type?: 'button' | 'submit' | 'reset';
  onClick?: (e: unknown) => void;
  className?: string;
  'aria-label'?: string;
  children?: unknown;
}
export declare function Button(props: ButtonProps): unknown;
