<template>
  <view class="page_diy_edit page_registration_information_edit" :style="{ paddingTop: vuex_custom_bar_height + 'px' }">
    <tn-nav-bar>报名信息</tn-nav-bar>
    <view class="page-custom " id="page_diy_edit" ref="scroll">
      <view class="custom-from">
        <view class="custom-from-item" v-for="(value, key) in extra_info" :key="key" v-if="extra_info">
          <view class="label">
            <text>{{ key }}</text>
          </view>
          <view class="content">
            <text>{{ value }}</text>
          </view>
        </view>
              <view v-if="$check_field('set', 'activity_name') || $check_field('add', 'activity_name') ||  $check_field('get', 'activity_name')" class="custom-from-item">
          <view class="label">
            <text>
              活动名称
            </text>
          </view>
              <!-- 文本 -->
                  <view class="content">
			<view class="input-block" v-if="(form['activity_name'] && $check_field('set','activity_name')) || (!form['activity_name'] && $check_field('add','activity_name'))">
				<input type="text" id="form_activity_name" v-model="form['activity_name']" placeholder="请输入活动名称" :disabled="disabledObj['activity_name_isDisabled']" />
							</view>
            <text v-else-if="$check_field('get','activity_name')">{{ form['activity_name'] }}</text>
          </view>
                    </view>
                    <view v-if="$check_field('set', 'activity_type') || $check_field('add', 'activity_type') ||  $check_field('get', 'activity_type')" class="custom-from-item">
          <view class="label">
            <text>
              活动类型
            </text>
          </view>
              <!-- 文本 -->
                  <view class="content">
			<view class="input-block" v-if="(form['activity_type'] && $check_field('set','activity_type')) || (!form['activity_type'] && $check_field('add','activity_type'))">
				<input type="text" id="form_activity_type" v-model="form['activity_type']" placeholder="请输入活动类型" :disabled="disabledObj['activity_type_isDisabled']" />
							</view>
            <text v-else-if="$check_field('get','activity_type')">{{ form['activity_type'] }}</text>
          </view>
                    </view>
                    <view v-if="$check_field('set', 'activity_time') || $check_field('add', 'activity_time') ||  $check_field('get', 'activity_time')" class="custom-from-item">
          <view class="label">
            <text>
              活动时间
            </text>
          </view>
              <!-- 文本 -->
                  <view class="content">
			<view class="input-block" v-if="(form['activity_time'] && $check_field('set','activity_time')) || (!form['activity_time'] && $check_field('add','activity_time'))">
				<input type="text" id="form_activity_time" v-model="form['activity_time']" placeholder="请输入活动时间" :disabled="disabledObj['activity_time_isDisabled']" />
							</view>
            <text v-else-if="$check_field('get','activity_time')">{{ form['activity_time'] }}</text>
          </view>
                    </view>
                    <view v-if="$check_field('set', 'activity_location') || $check_field('add', 'activity_location') ||  $check_field('get', 'activity_location')" class="custom-from-item">
          <view class="label">
            <text>
              活动地点
            </text>
          </view>
              <!-- 文本 -->
                  <view class="content">
			<view class="input-block" v-if="(form['activity_location'] && $check_field('set','activity_location')) || (!form['activity_location'] && $check_field('add','activity_location'))">
				<input type="text" id="form_activity_location" v-model="form['activity_location']" placeholder="请输入活动地点" :disabled="disabledObj['activity_location_isDisabled']" />
							</view>
            <text v-else-if="$check_field('get','activity_location')">{{ form['activity_location'] }}</text>
          </view>
                    </view>
                <view v-if="$check_field('set', 'community_users') || $check_field('add', 'community_users') ||  $check_field('get', 'community_users')" class="custom-from-item">
          <view class="label">
            <text>社团用户</text>
          </view>
          <view class="content">
            <uni-data-select
                    id="form_community_users" v-model="form['community_users']"
                    :localdata="list_user_community_users"
                    :clear="!disabledObj['community_users_isDisabled']"
                    :disabled="disabledObj['community_users_isDisabled']"
                    v-if="(form['community_users'] && $check_field('set', 'community_users')) || (!form['community_users'] && $check_field('add', 'community_users'))" style="width: 100%;">
            </uni-data-select>
            <text v-else-if="$check_field('get', 'community_users')">
              {{form['community_users']}}
            </text>
          </view>
        </view>
                <view v-if="$check_field('set', 'community_name') || $check_field('add', 'community_name') ||  $check_field('get', 'community_name')" class="custom-from-item">
          <view class="label">
            <text>
              社团名称
            </text>
          </view>
              <!-- 文本 -->
                  <view class="content">
			<view class="input-block" v-if="(form['community_name'] && $check_field('set','community_name')) || (!form['community_name'] && $check_field('add','community_name'))">
				<input type="text" id="form_community_name" v-model="form['community_name']" placeholder="请输入社团名称" :disabled="disabledObj['community_name_isDisabled']" />
							</view>
            <text v-else-if="$check_field('get','community_name')">{{ form['community_name'] }}</text>
          </view>
                    </view>
                <view v-if="$check_field('set', 'regular_user') || $check_field('add', 'regular_user') ||  $check_field('get', 'regular_user')" class="custom-from-item">
          <view class="label">
            <text>普通用户</text>
          </view>
          <view class="content">
            <uni-data-select
                    id="form_regular_user" v-model="form['regular_user']"
                    :localdata="list_user_regular_user"
                    :clear="!disabledObj['regular_user_isDisabled']"
                    :disabled="disabledObj['regular_user_isDisabled']"
                    v-if="(form['regular_user'] && $check_field('set', 'regular_user')) || (!form['regular_user'] && $check_field('add', 'regular_user'))" style="width: 100%;">
            </uni-data-select>
            <text v-else-if="$check_field('get', 'regular_user')">
              {{form['regular_user']}}
            </text>
          </view>
        </view>
                <view v-if="$check_field('set', 'user_name') || $check_field('add', 'user_name') ||  $check_field('get', 'user_name')" class="custom-from-item">
          <view class="label">
            <text>
              用户姓名
            </text>
          </view>
              <!-- 文本 -->
                  <view class="content">
			<view class="input-block" v-if="(form['user_name'] && $check_field('set','user_name')) || (!form['user_name'] && $check_field('add','user_name'))">
				<input type="text" id="form_user_name" v-model="form['user_name']" placeholder="请输入用户姓名" :disabled="disabledObj['user_name_isDisabled']" />
							</view>
            <text v-else-if="$check_field('get','user_name')">{{ form['user_name'] }}</text>
          </view>
                    </view>
                    <view v-if="$check_field('set', 'number_of_registrations') || $check_field('add', 'number_of_registrations') ||  $check_field('get', 'number_of_registrations')" class="custom-from-item">
          <view class="label">
            <text>
              报名人数
            </text>
          </view>
              <!-- 选项 -->
          <view class="content">
            <view class="filter-item" @click="showFilter('number_of_registrations')" v-if="(form['number_of_registrations'] && $check_field('set','number_of_registrations')) || (!form['number_of_registrations'] && $check_field('add','number_of_registrations'))">
              {{ filter_text.number_of_registrations || '请选择报名人数' }}
            </view>
            <text v-else-if="$check_field('get','number_of_registrations')">{{ form['number_of_registrations'] }}</text>
          </view>
            </view>
                    <view v-if="$check_field('set', 'registration_date') || $check_field('add', 'registration_date') ||  $check_field('get', 'registration_date')" class="custom-from-item">
          <view class="label">
            <text>
              报名日期
            </text>
          </view>
              <!-- 日期 -->
          <view class="content">
            <uni-datetime-picker :disabled="disabledObj['registration_date_isDisabled']" type="date"
                     id="form_registration_date" v-model="form['registration_date']" placeholder="请输入报名日期"
                     v-if="(form['registration_date'] && $check_field('set', 'registration_date')) || (!form['registration_date'] && $check_field('add', 'registration_date'))" />
            <text v-else-if="$check_field('get', 'registration_date')">
              {{form['registration_date']}}
            </text>
          </view>
	        </view>
                    <view v-if="$check_field('set', 'registration_notes') || $check_field('add', 'registration_notes') ||  $check_field('get', 'registration_notes')" class="custom-from-item">
          <view class="label">
            <text>
              报名备注
            </text>
          </view>
              <!-- 多文本 -->
          <view class="content">
            <textarea id="form_registration_notes" v-model="form['registration_notes']" v-if="(form['registration_notes'] && $check_field('set','registration_notes')) || (!form['registration_notes'] && $check_field('add','registration_notes'))" :disabled="disabledObj['registration_notes_isDisabled']"/>
            <text v-else-if="$check_field('get','registration_notes')">{{ form['registration_notes'] }}</text>
          </view>
            </view>
                    <view v-if="$check_field('set', 'check_in_qr_code') || $check_field('add', 'check_in_qr_code') ||  $check_field('get', 'check_in_qr_code')" class="custom-from-item">
          <view class="label">
            <text>
              签到二维码
            </text>
          </view>
              <!-- 图片 -->
          <!-- 修改权限 -->
          <view class="content" v-if="form['check_in_qr_code'] && $check_field('set', 'check_in_qr_code')">
            <image v-if="disabledObj['check_in_qr_code_isDisabled']" :src="$fullImgUrl(form['check_in_qr_code'])" />
            <image v-if="!disabledObj['check_in_qr_code_isDisabled']" :src="$fullImgUrl(form['check_in_qr_code'])" @click="change_img('check_in_qr_code')" />
          </view>
          <!-- 添加权限 -->
          <view class="content" v-else-if="!form['check_in_qr_code'] && $check_field('add', 'check_in_qr_code')">
            <view v-if="disabledObj['check_in_qr_code_isDisabled']" class="btn_add_img">
              <text>+</text>
            </view>
            <view v-if="!disabledObj['check_in_qr_code_isDisabled']" class="btn_add_img diy_text_row" @click="change_img('check_in_qr_code')">
              <text>+</text>
            </view>
          </view>
          <!-- 查询权限 -->
          <view class="content" v-else-if="$check_field('get', 'check_in_qr_code')">
            <image :src="$fullImgUrl(form['check_in_qr_code'])" />
          </view>
          <uni-icons style="display: none" class="forward" type="forward" id="form_img_check_in_qr_code"></uni-icons>
            </view>
              <view class="form-footer">
                  <view class="me-btn" @click="submitForm()">提交</view>
                </view>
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
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    {{ item.number_of_registrations }}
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
import mixin from '@/libs/mixins/page.js';
												export default {
  mixins: [mixin],
    components: {
												  },
  data() {
    return {
      url_get_obj: '~/api/registration_information/get_obj?',
      url_add: '~/api/registration_information/add?',
      url_set: '~/api/registration_information/set?',
	    today: new Date().toISOString().split('T')[0],
      extra_info: {},
      // 查询条件
      query: {
        registration_information_id: 0,
          activity_name: "",
            activity_type: "",
            activity_time: "",
            activity_location: "",
            community_users: 0,
            community_name: "",
            regular_user: 0,
            user_name: "",
            number_of_registrations: "",
            registration_date: "",
            registration_notes: "",
            check_in_qr_code: "",
        },
      obj: {
        registration_information_id: 0,
          activity_name:  '', // 活动名称
            activity_type:  '', // 活动类型
            activity_time:  '', // 活动时间
            activity_location:  '', // 活动地点
            community_users: 0, // 社团用户
            community_name:  '', // 社团名称
            regular_user: 0, // 普通用户
            user_name:  '', // 用户姓名
            number_of_registrations:  '', // 报名人数
            registration_date: this.$toTime(new Date().getTime(), "yyyy-MM-dd"),
            registration_notes:  '', // 报名备注
            check_in_qr_code:  '', // 签到二维码
        },
												      // 表单字段
      form: {
        registration_information_id: 0,
          activity_name:  '', // 活动名称
            activity_type:  '', // 活动类型
            activity_time:  '', // 活动时间
            activity_location:  '', // 活动地点
            community_users: 0, // 社团用户
            community_name:  '', // 社团名称
            regular_user: 0, // 普通用户
            user_name:  '', // 用户姓名
            number_of_registrations:  '', // 报名人数
            registration_date: this.$toTime(new Date().getTime(), "yyyy-MM-dd"),
            registration_notes:  '', // 报名备注
            check_in_qr_code:  '', // 签到二维码
        },
      disabledObj: {
          activity_name_isDisabled: false,
            activity_type_isDisabled: false,
            activity_time_isDisabled: false,
            activity_location_isDisabled: false,
            community_users_isDisabled: false,
            community_name_isDisabled: false,
            regular_user_isDisabled: false,
            user_name_isDisabled: false,
            number_of_registrations_isDisabled: false,
            registration_date_isDisabled: false,
            registration_notes_isDisabled: false,
            check_in_qr_code_isDisabled: false,
        },
												                            	        	        	        	        	          // 用户列表
      list_user_community_users: [],
        	        	          // 用户列表
      list_user_regular_user: [],
        	                      list_number_of_registrations: [],
    	        	        	        	          field: 'registration_information_id',
      table_key: 'registration_information',

												      uploadKey: '',
      uploadOptions: {
        url: this.$fullUrl('~/api/registration_information/upload')
      },
      currentFilterType: '', // 当前筛选类型
      popupTitle: '',
      // 选择器数据
      cascaderList: [],
      cascaderColumns: [[], [], []],
      cascaderIndex: [0, 0, 0],
      // 显示文本
      filter_text: {
  	  	  	  	  	  	  	  	  			    number_of_registrations: '',
	  	  	  	        },
      fieldCallbacks: {
  	  	  	  	  	  	  	  	  	  	  	  	        },
                              payTyep: null,
												    };
  },
  computed: {
    aiForm() {
      let form = {
                                                                                                                                                                                    };
      return form;
    },
																								  },
  methods: {
                        					submit_after(json, func) {
            const goBack = () => {
              // #ifdef H5
              if (this.$router) {
                this.$router.go(-1);
                return;
              }
              // #endif
              uni.navigateBack({ delta: 1 });
            };
						if(!this.form.registration_information_id){
  			    					    					    					    									      					    					    							                                      		      					    					    									      					    									      					    			                              this.$toast('提交成功');
							setTimeout(goBack, 1000);
						}else{
							goBack();
						}
					},
    /**
     * 提交前验证事件
     * @param {Object} 请求参数
     * @return {String} 验证成功返回null, 失败返回错误提示
     */
    async submit_check(param) {
                                                                                                                                                                                              if (!param.registration_date){
        return "报名日期不能为空";
      }
                                              let registration_notes_SensitiveWords = await this.filterSensitiveWords(param.registration_notes)
      if(registration_notes_SensitiveWords.length > 0){
        return '报名备注中包含敏感词: ' + registration_notes_SensitiveWords.join(',')
      }
                              return null;
    },
    async submit(payTyep) {
      if (this.extra_info && Object.keys(this.extra_info).length > 0) {
        this.form.extra = JSON.stringify(this.extra_info);
      }
      let param = undefined;
      let func = undefined;
      if (!param) {
        param = JSON.parse(JSON.stringify(this.form));
      }
      var pm = this.events("submit_before", Object.assign({}, param)) || param;
      var msg = await this.events("submit_check", pm);
      var ret;
      if (msg) {
        this.$toast(msg, "danger");
      } else {
        if (pm["product_album"]) {
          pm["product_album"] = JSON.stringify(pm["product_album"]);
        }
        if (pm["customization_requirements"]) {
          pm["customization_requirements"] = JSON.stringify(
            pm["customization_requirements"]
          );
        }
        pm.create_by = this.userInfo.user_id;
              if (payTyep == "pay") {
          pm.pay_state = '已支付';
        }
              ret = this.events("submit_main", pm, func);
      }
      return ret;
    },
    	                    	                    	                    	                    	        /**
    * 获取社团用户用户列表
    */
    async get_list_user_community_users() {
        var json = await this.$get("~/api/user/get_list?user_group=社团用户");
        if(json.result && json.result.list){
          json.result.list.map((o) => this.list_user_community_users.push({value:o.user_id,text:o.nickname + '-' + o.username}));
        }
        else if(json.error){
          console.error(json.error);
        }
    },
                    	                    	        /**
    * 获取普通用户用户列表
    */
    async get_list_user_regular_user() {
        var json = await this.$get("~/api/user/get_list?user_group=普通用户");
        if(json.result && json.result.list){
          json.result.list.map((o) => this.list_user_regular_user.push({value:o.user_id,text:o.nickname + '-' + o.username}));
        }
        else if(json.error){
          console.error(json.error);
        }
    },
            async get_user_session_regular_user(){
        var _this = this;
        var json = await this.$get("~/api/user_group/get_obj?name=普通用户");
        if(json.result && json.result.obj){
          var source_table = json.result.obj.source_table;
          var user_id = _this.userInfo.user_id;
          if (user_id){
            var url = "~/api/"+source_table+"/get_obj"
            this.$get(url, { user_id: _this.userInfo.user_id }, function (res) {
              if (res.result && res.result.obj) {
                var arr = []
                for (let key in res.result.obj) {
                  arr.push(key)
                }
                var arrForm = []
                for (let key in _this.form) {
                  arrForm.push(key)
                }
                _this.form["regular_user"] = user_id
                _this.disabledObj['regular_user' + '_isDisabled'] = true
                for (var i=0;i<arr.length;i++){
                  if (arr[i]!=='examine_state' && arr[i]!=='examine_reply') {
                    for (var j = 0; j < arrForm.length; j++) {
                      if (arr[i] === arrForm[j]) {
                        if (arr[i] !== "regular_user") {
                          _this.form[arrForm[j]] = res.result.obj[arr[i]]
                          _this.disabledObj[arrForm[j] + '_isDisabled'] = true
                          break;
                        }
                      }
                    }
                  }
                }
              }
            });
          }
        }
        else if(json.error){
          console.error(json.error);
        }
    },
                	                        /**
    * 获取报名人数列表
    */
    async get_list_number_of_registrations() {
              this.list_number_of_registrations = ['1'].map((o) => ({ 
          number_of_registrations: o, 
          children: [] 
        }));
        this.form.number_of_registrations = this.list_number_of_registrations[0].number_of_registrations;
        this.filter_text.number_of_registrations = this.list_number_of_registrations[0].number_of_registrations;
                },
                        	                    	                    	                    	                    uploadFile_(type, fileType) {
      if (fileType === 'video') {
        uni.chooseVideo({
          sourceType: ['album', 'camera'],
          success: (res) => {
            this.successChoose(res.tempFilePath, type);
          },
          fail: (err) => {
            console.error('选择视频失败:', err);
            uni.showToast({
              title: '选择视频失败',
              icon: 'none'
            });
          }
        });
        return;
      }
      if (fileType === 'audio') {
        // #ifdef H5
        const input = document.createElement('input');
        input.type = 'file';
        input.accept = 'audio/*';
        input.onchange = (e) => {
          if (e.target.files[0]) {
            const url = URL.createObjectURL(e.target.files[0]);
            this.successChoose(url, type);
            input.remove();
          }
        };
        document.body.appendChild(input);
        input.click();
        return;
        // #endif
        // #ifdef APP-PLUS
        plus.gallery.pick((e) => {
          this.successChoose(e.files[0], type);
        }, null, { filter: 'none', multiple: false });
        return;
        // #endif
        // #ifdef MP-WEIXIN
        wx.chooseMessageFile({
          count: 1,
          success: (res) => {
            this.successChoose(res.tempFiles[0].path, type);
          }
        });
        return;
        // #endif
      }
    },
    // 自动计算精度处理
		toFixed: function(num){
			if (!isNaN(num)) {
				return ((num + '').indexOf('.') == -1) ? num : num.toFixed(2);
			}
		},
    change_img(key_name) {
      var _self = this;
      _self.upload_img_flag = false;
      // 选择图像方法
      uni.chooseImage({
        count: 1,
        sizeType: ['original', 'compressed'], //可以指定是原图还是压缩图，默认二者都有
        // sourceType: ['album'], //从相册选择
        success: function (res) {
          const tempFilePaths = res.tempFilePaths;
          const uploadTask = uni.uploadFile({
            url: _self.$fullUrl('~/api/registration_information/upload?'),
            filePath: tempFilePaths[0],
            name: 'file',
            formData: {
              registration_information: 'test',
            },
            header: {
              'x-auth-token': _self.$store.state.app.userInfo.token,
            },
            success: function (uploadFileRes) {
              var filename = JSON.parse(uploadFileRes.data).result.url;
              var img_url = filename;
              _self.form[key_name] = img_url;
            },
          });

          uploadTask.onProgressUpdate(function (res) {
            _self.percent = res.progress;
            console.log('上传进度' + res.progress);
            console.log('已经上传的数据长度' + res.totalBytesSent);
            console.log('预期需要上传的数据总长度' + res.totalBytesExpectedToSend);
          });
        },
        error: function (e) {
          console.log(e);
        },
      });
    },
    // 显示筛选弹窗
    showFilter(type) {
      this.currentFilterType = type;
      switch (type) {
	        	        	        	        	        	        	        	        	                case 'number_of_registrations':
          this.popupTitle = '选择报名人数';
          this.initCascader(this.list_number_of_registrations);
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
																																																																																														      			  selectedText = selected.map(item => item.number_of_registrations).join(' / ');
                fieldValue = lastItem.number_of_registrations;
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
    /**
     * 获取对象后获取缓存表单
     * @param {Object} json
     * @param {Object} func
     */
    get_obj_before(param) {
      var form = uni.db.get('form');
      if (form) {
        delete form.examine_state;
        delete form.examine_reply;
        this.obj = uni.push(this.obj, form);
        this.form = uni.push(this.form, form);
      }
      var arr = [];
      for (let key in form) {
        arr.push(key);
      }
      for (var i = 0; i < arr.length; i++) {
        this.disabledObj[arr[i] + '_isDisabled'] = true;
		if(arr[i] === "source_table"){
			this.form['source_table'] = form[arr[i]]
		}
		if(arr[i] === "source_id"){
			this.form['source_id'] = form[arr[i]]
		}
		if(arr[i] === "source_user_id"){
			this.form['source_user_id'] = form[arr[i]]
		}
      }
                                              if (this.form["registration_date"] && JSON.stringify(this.form["registration_date"]).indexOf("-")===-1) {
        this.form["registration_date"] = this.$toTime(parseInt(this.form["registration_date"]), "yyyy-MM-dd")
      }
                  uni.db.del('form');
      return param;
    },
	
																								
    /**
     * 获取对象后获取缓存表单
     * @param {Object} json
     * @param {Object} func
     */
    get_obj_after(json, func) {
      var form = uni.db.get('form');
      var obj = Object.assign({}, form, this.obj);
      if (form) {
        this.obj = uni.push(this.obj, obj);
      }
      if (form) {
        this.form = uni.push(this.form, form);
      }
                                                                                                                                  if (func) {
        func(json);
      }
    },

                                                    handleUploadClick(key) {
      this.uploadKey = key;
      this.$refs.XeUpload.upload('file', {});
    },
    handleUploadCallback(e) {
      if (e.type == 'success') {
        try {
          if (this.uploadKey == 'checkForm') {
            this.checkForm.file = [{
              name: e.data[0].response.result.url.split('/upload/')[1],
              url: e.data[0].response.result.url,
            }];
          } else {
            this[this.uploadKey] = e.data[0].response.result.url;
          }
          uni.showToast({ title: '上传成功',icon: 'success',duration: 2000 });

        } catch (error) {
          uni.showToast({ title: '处理上传数据失败',icon: 'none',duration: 3000 });
        }
      } else {
        console.log('上传失败: ', e);
      }
    },
                            close_(type) {
                                                    },
    submitForm(payTyep) {
    this.payTyep = payTyep
                                                                                                      if (this.extra_info && Object.keys(this.extra_info).length > 0) {
        this.form.extra = JSON.stringify(this.extra_info);
      }
      setTimeout(() => {
        this.submit(payTyep);
      }, 500);
    },
  },
  onLoad(e) {
    if(e.info) {
      this.extra_info = JSON.parse(decodeURIComponent(decodeURIComponent(e.info)));
    }
                                  this.get_list_user_community_users();
                this.get_user_session_regular_user();
        this.get_list_user_regular_user();
              this.get_list_number_of_registrations();
                          },
};
</script>

<style lang="scss" scoped>
  .detailed_address {
    width: 100%;
    background-color: #f7f6f6;
    border: 1px solid #eaeaea;
    border-radius: 5px;
    padding: 8px;
    min-height: 35px;
  }
  .face-content {
    height: 460rpx !important;
    width: 500rpx;
    background-color: transparent !important;
  }

  .face-content .face-img {
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }

  .face-content .face-img .img-wrap {
    width: 100%;
    height: 100%;
  }

  .face-content .face-img .add-img {
    flex: 1;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 32px;
  }

  .face-content button {
    font-size: 14rpx;
    margin-top: 5rpx;
  }

  .account_login .face-content {
    background-color: #ffffff;
  }

  .face-content .face-camera {
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }

  // 编辑器样式
  .editor-item {
    flex: 1;
    min-height: 400px;
    border: 1px solid #e4e4e4;
    max-height: 500px;
  }
.filter-item {
  border: 1px solid #e5e5e5;
  color: #6a6a6a;
  text-align: center;
  width: 100%;
  height: 36px;
  line-height: 36px;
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
.content.audio, .content.video, .content.file {
  flex-direction: column;
  justify-content: start;
  width: calc(100% - 80px);
  align-items: start !important;
  .file-url {
    word-break: break-all;
    width: 100%;
  }
}
.pay-model .pay-model-inn {
	z-index: 9;
}
.related-notes-list {
  display: flex;
  flex-wrap: wrap;
  width: 100%;
  box-sizing: border-box;
}

.related-notes-item {
  position: relative;
  width: 160rpx;
  height: 160rpx;
  margin-right: 30rpx;
  margin-bottom: 30rpx;
  flex-shrink: 0;
}

.related-notes-image {
  width: 100% !important;
  height: 100% !important;
  border-radius: 10rpx;
  display: block;
}

.related-notes-remove {
  position: absolute;
  top: -20rpx;
  right: -20rpx;
  width: 44rpx;
  height: 44rpx;
  line-height: 44rpx;
  border-radius: 50%;
  background-color: #F56C6C;
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 32rpx;
  cursor: pointer;
  box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.2);
}

.related-notes-add {
  width: 160rpx;
  height: 160rpx;
  border: 2rpx dashed #ccc;
  border-radius: 10rpx;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: #999;
  cursor: pointer;
  background-color: #fafafa;
  margin-bottom: 30rpx;
  flex-shrink: 0;
  box-sizing: border-box;
}

.related-notes-add text {
  font-size: 28rpx;
  margin-top: 10rpx;
}

.related-notes-add::before {
  content: "+";
  font-size: 60rpx;
  line-height: 50rpx;
  color: #ccc;
}
</style>
