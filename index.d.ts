/**
 * g360-signature - Web component para branding G360
 *
 * @example
 * ```html
 * <g360-signature mode="own"></g360-signature>
 * <g360-signature mode="powered" version="3.1"></g360-signature>
 * ```
 */
export class G360Signature extends HTMLElement {
  /** Modo de visualización: "own" (G360 by ccusi) o "powered" (powered by G360) */
  mode: 'own' | 'powered';

  /** Versión opcional a mostrar */
  version: string;

  static readonly observedAttributes: string[];
}

declare global {
  interface HTMLElementTagNameMap {
    'g360-signature': G360Signature;
  }
}
