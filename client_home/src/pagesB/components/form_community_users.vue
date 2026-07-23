<template>
  <view class="diy_register">
      <view v-if="$check_register_field('add', 'persons_name', '/community_users/view')" class="diy_register_field col-md-6">
      <view class="diy_title">
        <text> 人员姓名 </text>
      </view>
                  <!-- 文本 -->
        <view class="diy_field diy_text">
          <input type="text" id="form_persons_name" v-model="form['persons_name']" @blur="handleBlur($event.target.value,'persons_name')"  placeholder="请输入人员姓名" />
        </view>
              </view>
        <view v-if="$check_register_field('add', 'staff_age', '/community_users/view')" class="diy_register_field col-md-6">
      <view class="diy_title">
        <text> 人员年龄 </text>
      </view>
                  <!-- 文本 -->
        <view class="diy_field diy_text">
          <input type="text" id="form_staff_age" v-model="form['staff_age']" @blur="handleBlur($event.target.value,'staff_age')"  placeholder="请输入人员年龄" />
        </view>
              </view>
        <view v-if="$check_register_field('add', 'personnel_gender', '/community_users/view')" class="diy_register_field col-md-6">
      <view class="diy_title">
        <text> 人员性别 </text>
      </view>
          <!-- 选项 -->
      <!-- #ifdef MP-WEIXIN -->
      <view class="diy_field diy_down">
        <picker mode="selector" style="width: 100%;" :range="list_personnel_gender" range-key="personnel_gender" @change="select_personnel_gender">
          <view class="filter-item">
            {{ form.personnel_gender || '请选择人员性别' }}
          </view>
        </picker>
      </view>
      <!-- #endif -->
      <!-- #ifndef MP-WEIXIN -->
      <view class="diy_field diy_down">
        <view class="filter-item" @click="showFilter('personnel_gender')">
          {{ filter_text.personnel_gender || '请选择人员性别' }}
        </view>
      </view>
      <!-- #endif -->
        </view>
        <view v-if="$check_register_field('add', 'contact_phone', '/community_users/view')" class="diy_register_field col-md-6">
      <view class="diy_title">
        <text> 联系电话 </text>
      </view>
                  <!-- 文本 -->
        <view class="diy_field diy_text">
          <input type="text" id="form_contact_phone" v-model="form['contact_phone']" @blur="handleBlur($event.target.value,'contact_phone')"  placeholder="请输入联系电话" />
        </view>
              </view>
                      <!--分类选择器-->
        <uni-popup ref="filterPopup" type="bottom" background-color="#fff">
          <view class="filter-popup">
            <view class="popup-header">
              <text class="popup-title">{{ popupTitle }}</text>
              <text class="popup-close" @click="hideFilter">取消</text>
            </view>
            <picker-view class="cascader-picker" :value="cascaderIndex" @change="cascaderPickerChange" :key="cascaderColumns.length" 
              indicator-style="height: 50px;">
              <picker-view-column v-for="(column, colIndex) in cascaderColumns" :key="colIndex">
                <view class="picker-item" :class="{ active: cascaderIndex[colIndex] === 0 }">全部</view>
                <view v-for="(item, index) in column" :key="index" class="picker-item"
                  :class="{ active: cascaderIndex[colIndex] === index + 1 }">
                                                                                                                                                                                                                                  {{ item.personnel_gender }}
                </view>
              </picker-view-column>
            </picker-view>

            <view class="popup-footer">
              <button class="confirm-btn" @click="confirmFilter">确定</button>
            </view>
          </view>
        </uni-popup>
                  </view>
</template>

<script>
                import { uploadFilePathApi, uploadFileApi } from '@/api/common.js';
export default {
  model: {
    prop: 'form',
    event: 'change',
  },
  props: {
    form: {
      type: Object,
      default: () => {
        return {
          url_upload: '~/api/community_users/upload?',
        };
      },
    },
  },
  data() {
    return {
                    "list_personnel_gender": [],
            				              currentFilterType: '', // 当前筛选类型
      popupTitle: '',
      // 选择器数据
      cascaderList: [],
      cascaderColumns: [[], [], []],
      cascaderIndex: [0, 0, 0],
      // 显示文本
      filter_text: {
  	  	  			    personnel_gender: '',
	  	        },
      fieldCallbacks: {
  	  	  	  	        },
    };
  },
  methods: {
                      /**
     * 获取人员性别列表
     */
    async get_list_personnel_gender() {
          this.list_personnel_gender = ['男','女'].map((o) => ({ 
          personnel_gender: o, 
          children: [] 
      }));
      this.form["personnel_gender"] = this.list_personnel_gender[0].personnel_gender;
            },
    change_personnel_gender(val) {
      if (val === "全部" || val === "") {
        this.$emit('change',{"value":"","type":"personnel_gender"})
      }else{
        this.$emit('change',{"value":val,"type":"personnel_gender"})
      }
            },
        select_personnel_gender(e) {
      const idx = Number(e.detail.value);
      const item = this.list_personnel_gender[idx];
      const val = item ? item.personnel_gender : '';
      this.form.personnel_gender = val;
      this.filter_text.personnel_gender = val;
      this.$emit('change', { value: val, type: 'personnel_gender' });
      this.callFieldCallback('personnel_gender', val);
    },
                        /**
     * 上传图片
     * @param {Object} param文件参数
     */
    change_img(key_name) {
      var _self = this;
      _self.upload_img_flag = false;
      // 选择图像方法
      uni.chooseImage({
        count: 1,
        sizeType: ['original', 'compressed'], //可以指定是原图还是压缩图，默认二者都有
        sourceType: ['album'], //从相册选择
        success: (res) => {
          console.log('开始上传图片');
          console.log(tempFilePaths);
          const tempFilePaths = res.tempFilePaths;
          const filePath = tempFilePaths[0];
          uploadFilePathApi(
                  undefined,
                  filePath,
                  undefined,
                  {
                    i_want_to_customize: 'test',
                  },
                  (task) => {
                    task.onProgressUpdate((res) => {
                      this.percent = res.progress;
                      console.log('上传进度' + res.progress);
                      console.log('已经上传的数据长度' + res.totalBytesSent);
                      console.log('预期需要上传的数据总长度' + res.totalBytesExpectedToSend);
                    });
                  }
          ).then((res) => {
            const filename = res.result.url;
            _self.$delete(this.form, key_name);
            _self.$set(this.form, key_name, filename);
            _self.handleBlur(filename, key_name);
          });
        },
        error: function (e) {
          console.log(e);
        },
      });
    },
    handleBlur(value, type) {
      this.$emit('change', { value, type });
    },
    // 显示筛选弹窗
    showFilter(type) {
      this.currentFilterType = type;
      switch (type) {
	        	        	                case 'personnel_gender':
          this.popupTitle = '选择人员性别';
          this.initCascader(this.list_personnel_gender);
          break;
        	        	      }
      this.$refs.filterPopup.open();
    },
	initCascader(list) {
		this.cascaderList = list;
		const maxDepth = Math.max(1, this.getMaxDepth(list));
		this.cascaderColumns = Array(maxDepth).fill().map(() => []);
		this.cascaderIndex = Array(maxDepth).fill(0);
		this.cascaderColumns[0] = list;
		// 递归设置后续列数据
		this.updateCascaderColumns(0);
	},
	// 计算最大深度
	getMaxDepth(list, depth = 1) {
		if (!list || list.length === 0) return depth;
		let max = depth;
		for (let item of list) {
			if (item.children && item.children.length > 0) {
				const childDepth = this.getMaxDepth(item.children, depth + 1);
				max = Math.max(max, childDepth);
			}
		}
		return max;
	},
	// 更新级联列数据
	updateCascaderColumns(level) {
		// 更新当前层级的下一个层级
		const nextLevel = level + 1;
		if (nextLevel >= this.cascaderColumns.length) return;
		
		const currentList = this.cascaderColumns[level];
		const currentIndex = this.cascaderIndex[level];

		if (currentIndex > 0 && currentList[currentIndex - 1]?.children) {
			this.cascaderColumns[nextLevel] = currentList[currentIndex - 1].children;
		} else {
			this.cascaderColumns[nextLevel] = [];
		}
		this.$forceUpdate();
			// 递归更新后续层级
		this.updateCascaderColumns(nextLevel);
	},
	// 选择器变化
	cascaderPickerChange(e) {
		const value = e.detail.value;
		// 找出变化的层级
		let changedLevel = 0;
		for (let i = 0; i < value.length; i++) {
			if (value[i] !== this.cascaderIndex[i]) {
				changedLevel = i;
				break;
			}
		}
		// 更新索引
		this.cascaderIndex = value;
		this.updateCascaderColumns(changedLevel);

		// 重置后续级别的索引为0
		for (let i = changedLevel + 1; i < this.cascaderIndex.length; i++) {
			this.cascaderIndex[i] = 0;
		}
	},
	// 确认选择
	confirmFilter() {
		let selectedText = '';
		let queryValue = '';

		const selected = [];
    let fieldValue = '';
		for (let i = 0; i < this.cascaderColumns.length; i++) {
			if (this.cascaderIndex[i] > 0) {
				const item = this.cascaderColumns[i][this.cascaderIndex[i] - 1];
				selected.push(item);
			}
		}

		if (selected.length > 0) {
			const lastItem = selected[selected.length - 1];
																																									selectedText = selected.map(item => item.personnel_gender).join(' / ');
            fieldValue = lastItem.personnel_gender;
    }else{
			selectedText = '';
      fieldValue = '';
		}


		// 更新显示文本和查询条件
		this.filter_text[this.currentFilterType] = selectedText;
    this.form[this.currentFilterType] = fieldValue;

    this.callFieldCallback(this.currentFilterType, fieldValue);

		this.hideFilter();
	},
	hideFilter() {
		this.$refs.filterPopup.close();
	},
  callFieldCallback(fieldType, value) {
    const callbackName = this.fieldCallbacks[fieldType];
    if (callbackName && typeof this[callbackName] === 'function') {
      this[callbackName](value);
    }
  },
  },
  mounted() {
              this.get_list_personnel_gender();
          },
};
</script>
<style scoped>
.filter-item {
  border: 1px solid #e5e5e5;
  color: #6a6a6a;
  text-align: center;
  margin-bottom: 10px;
  width: 100%;
}

.filter-popup {
	background: #fff;
	border-radius: 16px 16px 0 0;
	height: 60vh;
	display: flex;
	flex-direction: column;
}

.popup-header {
	display: flex;
	justify-content: space-between;
	align-items: center;
	padding: 16px 20px;
	border-bottom: 1px solid #f0f0f0;
}

.popup-title {
	font-size: 18px;
	font-weight: 600;
	color: #333;
}

.popup-close {
	font-size: 16px;
	color: #666;
}

.single-picker,
.cascader-picker {
	flex: 1;
	height: 300px;
}

.picker-item {
	display: flex;
	align-items: center;
	justify-content: center;
	height: 50px;
	font-size: 16px;
	color: #666;
}

.picker-item.active {
	color: #0079fe;
	font-weight: 600;
}

.popup-footer {
	padding: 16px 20px;
	border-top: 1px solid #f0f0f0;
}

.confirm-btn {
	width: 100%;
	background: #0079fe;
	color: #fff;
	border: none;
	border-radius: 8px;
	padding: 12px;
	font-size: 16px;
}
</style>