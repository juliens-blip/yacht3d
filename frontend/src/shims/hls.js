export const Events = {};

export default class Hls {
  static isSupported() {
    return false;
  }
  constructor() {
    throw new Error('Hls.js is not supported in this build.');
  }
}
