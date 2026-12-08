// 单品走马灯：一件商品的图片按顺序排开，只响应手动滑动。
Component({
  properties: {
    images: { type: Array, value: [] },   // [{ src, color }]
    spuId: { type: Number, value: 0 }
  },
  methods: {
    goPdp(e) {
      const color = e.currentTarget.dataset.color;
      let url = '/pages/pdp/pdp?id=' + this.data.spuId;
      if (color !== undefined && color !== null && color !== '') url += '&color=' + color;
      wx.navigateTo({ url });
    }
  }
});
